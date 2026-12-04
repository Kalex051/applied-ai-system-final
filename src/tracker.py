"""Tracker: saves every analysis and the human reviewer's feedback."""

import json
import logging
from datetime import datetime, timezone
from pathlib import Path

logger = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parent.parent
REPORTS_PATH = ROOT / "data" / "reports.jsonl"
LOG_PATH = ROOT / "logs" / "tracker.log"
PREVIEW_LENGTH = 200


def setup_logging():
    """Send log messages to logs/tracker.log."""
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        handlers=[logging.FileHandler(LOG_PATH, encoding="utf-8")],
    )


def save_report(message, result, human_label=None):
    """Append one report to data/reports.jsonl. Returns the record, or None on failure."""
    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "message_preview": message[:PREVIEW_LENGTH],
        "verdict": result["verdict"],
        "confidence": result["confidence"],
        "indicators": result["indicators"],
        "mode": result["mode"],
        "human_label": human_label,
    }
    try:
        REPORTS_PATH.parent.mkdir(parents=True, exist_ok=True)
        with REPORTS_PATH.open("a", encoding="utf-8") as file:
            file.write(json.dumps(record) + "\n")
    except OSError as error:
        logger.error("Could not save report: %s", error)
        return None
    logger.info("Saved report: %s (human label: %s)", record["verdict"], human_label)
    return record


def load_reports():
    """Read all saved reports, skipping any damaged lines."""
    if not REPORTS_PATH.exists():
        return []
    reports = []
    for line in REPORTS_PATH.read_text(encoding="utf-8").splitlines():
        try:
            reports.append(json.loads(line))
        except json.JSONDecodeError:
            logger.warning("Skipped a damaged report line")
    return reports


def summarize(reports):
    """Count verdicts and how often the human agreed with the AI."""
    counts = {}
    reviewed = 0
    agreed = 0
    for report in reports:
        counts[report["verdict"]] = counts.get(report["verdict"], 0) + 1
        if report.get("human_label"):
            reviewed += 1
            if report["human_label"] == report["verdict"]:
                agreed += 1
    return {"total": len(reports), "counts": counts, "reviewed": reviewed, "agreed": agreed}
