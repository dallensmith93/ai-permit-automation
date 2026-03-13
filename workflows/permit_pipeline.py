"""Coordinates the AI permit automation workflow."""

from __future__ import annotations

import asyncio
import json
import logging
from pathlib import Path
from typing import Any

from agents.ai_decision_agent import AIDecisionAgent
from agents.form_parser_agent import FormParserAgent
from agents.jurisdiction_agent import JurisdictionAgent
from agents.monitoring_agent import MonitoringAgent
from agents.orchestrator_agent import OrchestratorAgent
from agents.permit_filer_agent import PermitFilerAgent
from ai.llm_client import LLMClient
from automation.browser_manager import BrowserManager
from automation.form_filler import FormFiller
from config.settings import (
    AUTOMATION_LOG_FILE,
    JURISDICTION_RULES_FILE,
    PERMIT_REQUESTS_FILE,
    SUBMISSION_RECORDS_FILE,
    configure_logging,
)


def load_permit_requests(path: Path = PERMIT_REQUESTS_FILE) -> list[dict[str, Any]]:
    """Load permit requests from disk."""
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def build_orchestrator() -> OrchestratorAgent:
    """Build the default set of agents for the workflow."""
    logger = logging.getLogger("permit_automation")
    monitoring_agent = MonitoringAgent(
        logger=logger,
        records_path=SUBMISSION_RECORDS_FILE,
    )
    return OrchestratorAgent(
        jurisdiction_agent=JurisdictionAgent(JURISDICTION_RULES_FILE),
        ai_decision_agent=AIDecisionAgent(LLMClient()),
        form_parser_agent=FormParserAgent(),
        permit_filer_agent=PermitFilerAgent(
            browser_manager=BrowserManager(),
            form_filler=FormFiller(),
        ),
        monitoring_agent=monitoring_agent,
    )


async def run_pipeline_async(
    permit_request: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Run the permit automation workflow asynchronously."""
    configure_logging(AUTOMATION_LOG_FILE)
    if permit_request is None:
        permit_requests = load_permit_requests()
        if not permit_requests:
            raise ValueError("No permit requests found.")
        permit_request = permit_requests[0]

    orchestrator = build_orchestrator()
    return await orchestrator.run(permit_request)


def run_pipeline(permit_request: dict[str, Any] | None = None) -> dict[str, Any]:
    """Synchronous wrapper for the workflow pipeline."""
    return asyncio.run(run_pipeline_async(permit_request))
