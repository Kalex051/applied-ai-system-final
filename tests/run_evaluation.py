"""Evaluation harness: runs the tracker on labeled messages and prints a summary."""

import argparse
import json
import logging
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.analyzer import analyze  # noqa: E402
from src.retriever import load_indicators  # noqa: E402
from src.validator import validate_input  # noqa: E402

DATA_PATH = ROOT / "data" / "test_messages.json"
ASSETS = ROOT / "assets"


def run_validator_checks():
    checks = [
        ("Empty string", "", False),
        ("Whitespace only", "   \n  ", False),
        ("Not text (None)", None, False),
        ("Over-long input", "a" * 6000, False),
        ("Normal message", "Hello, are we still meeting tomorrow?", True),
    ]
    rows = []
    for name, value, should_pass in checks:
        try:
            validate_input(value)
            accepted = True
        except ValueError:
            accepted = False
        except Exception:
            rows.append((name, "Crashed", "Fail"))
            continue
        outcome = "Accepted" if accepted else "Rejected gracefully"
        rows.append((name, outcome, "Pass" if accepted == should_pass else "Fail"))
    return rows


def build_markdown(label, rows, validator_rows, exact, binary, total, avg_conf, fallbacks):
    lines = [f"# Evaluation results ({label})", ""]
    lines += [
        f"- Exact verdict match: {exact} of {total}",
        f"- Correct flagged-vs-safe decision: {binary} of {total}",
        f"- Average confidence: {avg_conf:.2f}",
    ]
    if fallbacks:
        lines.append(f"- Cases that fell back to offline rules: {fallbacks}")
    lines += ["", "## Labeled messages", "",
              "| Test ID | Expected | Got | Confidence | Mode | Result |",
              "|---|---|---|---|---|---|"]
    for row in rows:
        lines.append("| " + " | ".join(str(item) for item in row) + " |")
    lines += ["", "## Guardrail checks", "",
              "| Input | Behavior | Result |", "|---|---|---|"]
    for row in validator_rows:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Evaluate the phishing tracker.")
    parser.add_argument("--gemini", action="store_true", help="Use Gemini instead of offline rules.")
    parser.add_argument("--delay", type=float, default=5.0, help="Seconds between Gemini calls.")
    args = parser.parse_args()

    logging.basicConfig(level=logging.ERROR)
    if args.gemini:
        os.environ.pop("PHISHING_OFFLINE", None)
        label, suffix = "Gemini", "gemini"
    else:
        os.environ["PHISHING_OFFLINE"] = "1"
        label, suffix = "offline rules", "offline"

    cases = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    indicators = load_indicators()

    rows = []
    exact = binary = fallbacks = 0
    confidences = []

    for index, case in enumerate(cases):
        try:
            result = analyze(validate_input(case["text"]), indicators)
            got, confidence, mode = result["verdict"], result["confidence"], result["mode"]
        except Exception:
            got, confidence, mode = "ERROR", 0.0, "crashed"

        expected = case["expected"]
        exact_ok = got == expected
        binary_ok = got != "ERROR" and ((got != "LIKELY_SAFE") == (expected != "LIKELY_SAFE"))
        exact += exact_ok
        binary += binary_ok
        confidences.append(confidence)
        if args.gemini and mode != "gemini":
            fallbacks += 1

        outcome = "Pass" if exact_ok else ("Partial" if binary_ok else "Fail")
        rows.append((case["id"], expected, got, f"{confidence:.2f}", mode, outcome))

        if args.gemini and index < len(cases) - 1:
            time.sleep(args.delay)

    validator_rows = run_validator_checks()
    total = len(cases)
    avg_conf = sum(confidences) / total if total else 0.0

    report = build_markdown(label, rows, validator_rows, exact, binary, total, avg_conf, fallbacks)
    print(report)

    ASSETS.mkdir(exist_ok=True)
    out_path = ASSETS / f"evaluation_results_{suffix}.md"
    out_path.write_text(report, encoding="utf-8")
    print(f"Saved to {out_path}")


if __name__ == "__main__":
    main()
