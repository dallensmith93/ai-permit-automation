"""Tracks workflow execution, logs events, and saves records."""

from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any


class MonitoringAgent:
    """Records workflow events and submission records."""

    def __init__(self, logger: logging.Logger, records_path: Path) -> None:
        self.logger = logger
        self.records_path = records_path

    def log_workflow_start(self, permit_request: dict[str, Any]) -> None:
        self.logger.info("workflow_start", extra={"event_payload": permit_request})

    def log_agent_decision(self, agent_name: str, decision: dict[str, Any]) -> None:
        self.logger.info(
            "agent_decision",
            extra={"event_payload": {"agent": agent_name, "decision": decision}},
        )

    def log_browser_result(self, result: dict[str, Any]) -> None:
        log_method = self.logger.info if result["status"] == "SUCCESS" else self.logger.error
        log_method("browser_automation_result", extra={"event_payload": result})

    def log_failure(self, result: dict[str, Any]) -> None:
        self.logger.error("workflow_failure", extra={"event_payload": result})

    async def run_with_retry(self, operation: Any, *args: Any, **kwargs: Any) -> dict[str, Any]:
        last_error: Exception | None = None
        for attempt in range(1, 3):
            try:
                if attempt > 1:
                    self.logger.info(
                        "retry_attempt",
                        extra={"event_payload": {"attempt": attempt}},
                    )
                return await operation(*args, **kwargs)
            except Exception as exc:  # pragma: no cover - exercised in failure scenarios
                last_error = exc
                self.logger.error(
                    "automation_attempt_failed",
                    extra={
                        "event_payload": {
                            "attempt": attempt,
                            "error": str(exc),
                        }
                    },
                )

        assert last_error is not None
        raise last_error

    def save_submission_record(self, workflow_result: dict[str, Any]) -> None:
        existing_records: list[dict[str, Any]] = []
        if self.records_path.exists():
            with self.records_path.open("r", encoding="utf-8") as handle:
                existing_records = json.load(handle)

        existing_records.append(workflow_result)
        with self.records_path.open("w", encoding="utf-8") as handle:
            json.dump(existing_records, handle, indent=2)
