"""Application settings for the permit automation project."""

from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
LOG_DIR = BASE_DIR / "logs"
AUTOMATION_LOG_FILE = LOG_DIR / "automation.log"
PERMIT_REQUESTS_FILE = DATA_DIR / "permit_requests.json"
JURISDICTION_RULES_FILE = DATA_DIR / "jurisdiction_rules.json"
SUBMISSION_RECORDS_FILE = DATA_DIR / "submission_records.json"


class JsonLogFormatter(logging.Formatter):
    """Formats log records as one-line JSON."""

    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        if hasattr(record, "event_payload"):
            payload["event_payload"] = record.event_payload
        return json.dumps(payload)


def configure_logging(log_path: Path = AUTOMATION_LOG_FILE) -> logging.Logger:
    """Initialize the shared workflow logger."""
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not SUBMISSION_RECORDS_FILE.exists():
        SUBMISSION_RECORDS_FILE.write_text("[]", encoding="utf-8")

    logger = logging.getLogger("permit_automation")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()

    handler = logging.FileHandler(log_path, encoding="utf-8")
    handler.setFormatter(JsonLogFormatter())
    logger.addHandler(handler)
    logger.propagate = False
    return logger
