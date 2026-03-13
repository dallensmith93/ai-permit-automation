"""Coordinates the end-to-end permit automation workflow."""

from __future__ import annotations

from typing import Any

from agents.ai_decision_agent import AIDecisionAgent
from agents.form_parser_agent import FormParserAgent
from agents.jurisdiction_agent import JurisdictionAgent
from agents.monitoring_agent import MonitoringAgent
from agents.permit_filer_agent import PermitFilerAgent


class OrchestratorAgent:
    """Top-level controller for permit processing."""

    def __init__(
        self,
        jurisdiction_agent: JurisdictionAgent,
        ai_decision_agent: AIDecisionAgent,
        form_parser_agent: FormParserAgent,
        permit_filer_agent: PermitFilerAgent,
        monitoring_agent: MonitoringAgent,
    ) -> None:
        self.jurisdiction_agent = jurisdiction_agent
        self.ai_decision_agent = ai_decision_agent
        self.form_parser_agent = form_parser_agent
        self.permit_filer_agent = permit_filer_agent
        self.monitoring_agent = monitoring_agent

    async def run(self, permit_request: dict[str, Any]) -> dict[str, Any]:
        """Execute the coordinated permit workflow."""
        self.monitoring_agent.log_workflow_start(permit_request)

        try:
            jurisdiction = self.jurisdiction_agent.resolve(permit_request)
            self.monitoring_agent.log_agent_decision("jurisdiction_agent", jurisdiction)

            permit_decision = self.ai_decision_agent.decide(permit_request, jurisdiction)
            self.monitoring_agent.log_agent_decision("ai_decision_agent", permit_decision)

            submission_result = await self.monitoring_agent.run_with_retry(
                self.permit_filer_agent.file,
                permit_request=permit_request,
                jurisdiction=jurisdiction,
                permit_decision=permit_decision,
                form_parser_agent=self.form_parser_agent,
            )
            self.monitoring_agent.log_browser_result(submission_result)

            workflow_result = {
                "request": permit_request,
                "jurisdiction": jurisdiction,
                "permit_decision": permit_decision,
                "submission_result": submission_result,
                "status": submission_result["status"],
            }
            self.monitoring_agent.save_submission_record(workflow_result)
            return workflow_result
        except Exception as exc:
            failure_result = {
                "request": permit_request,
                "status": "FAILED",
                "error": str(exc),
            }
            self.monitoring_agent.log_failure(failure_result)
            self.monitoring_agent.save_submission_record(failure_result)
            raise
