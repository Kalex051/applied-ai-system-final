"""Retriever: finds the phishing indicators most relevant to a message."""

import logging
from pathlib import Path

logger = logging.getLogger(__name__)

DEFAULT_PATH = Path(__file__).resolve().parent.parent / "data" / "phishing_indicators.md"
SEVERITY_WEIGHTS = {"high": 3, "medium": 2, "low": 1}


def load_indicators(path=DEFAULT_PATH):
    """Read the markdown knowledge base into a list of indicator dictionaries."""
    path = Path(path)
    if not path.exists():
        logger.error("Knowledge base not found at %s", path)
        raise FileNotFoundError(f"Knowledge base not found: {path}")

    indicators = []
    current = None

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if line.startswith("## "):
            if current:
                indicators.append(current)
            current = {
                "title": line[3:].strip(),
                "keywords": [],
                "severity": "medium",
                "description": "",
            }
        elif current is None or not line:
            continue
        elif line.lower().startswith("keywords:"):
            parts = line.split(":", 1)[1].split(",")
            current["keywords"] = [p.strip().lower() for p in parts if p.strip()]
        elif line.lower().startswith("severity:"):
            current["severity"] = line.split(":", 1)[1].strip().lower()
        else:
            separator = " " if current["description"] else ""
            current["description"] += separator + line

    if current:
        indicators.append(current)

    logger.info("Loaded %d indicators from knowledge base", len(indicators))
    return indicators


def retrieve(text, indicators=None, top_k=5):
    """Return up to top_k indicators that match the text, best matches first."""
    if indicators is None:
        indicators = load_indicators()

    lowered = text.lower()
    results = []

    for indicator in indicators:
        matched = [k for k in indicator["keywords"] if k in lowered]
        if matched:
            weight = SEVERITY_WEIGHTS.get(indicator["severity"], 2)
            results.append(
                {
                    "title": indicator["title"],
                    "severity": indicator["severity"],
                    "description": indicator["description"],
                    "matched_keywords": matched,
                    "score": len(matched) * weight,
                }
            )

    results.sort(key=lambda r: r["score"], reverse=True)
    top = results[:top_k]
    logger.info("Retrieved %d indicator(s) for message", len(top))
    return top


if __name__ == "__main__":
    from src.validator import validate_input

    logging.basicConfig(level=logging.INFO)
    sample = (
        "URGENT: Your account has been suspended. Verify your password "
        "within 24 hours at http://secure-login-bank.example.com or it "
        "will be closed. Dear customer, act now."
    )
    cleaned = validate_input(sample)
    for hit in retrieve(cleaned):
        print(f"[{hit['severity'].upper()}] {hit['title']} "
              f"(score {hit['score']}): {hit['matched_keywords']}")
