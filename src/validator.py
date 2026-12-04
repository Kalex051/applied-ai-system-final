"""Input validation and guardrails for the phishing tracker."""

import logging

logger = logging.getLogger(__name__)

MAX_LENGTH = 5000


def validate_input(text):
    """Return cleaned text, or raise ValueError with a friendly message."""
    if text is None or not isinstance(text, str):
        logger.warning("Rejected input: not a string")
        raise ValueError("Input must be text.")

    cleaned = text.strip()

    if not cleaned:
        logger.warning("Rejected input: empty")
        raise ValueError("Input is empty. Please paste a message to check.")

    if len(cleaned) > MAX_LENGTH:
        logger.warning("Rejected input: too long (%d characters)", len(cleaned))
        raise ValueError(
            f"Input is too long ({len(cleaned)} characters). "
            f"Please keep it under {MAX_LENGTH}."
        )

    logger.info("Input accepted (%d characters)", len(cleaned))
    return cleaned
