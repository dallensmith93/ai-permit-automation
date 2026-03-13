"""Uses an LLM abstraction to determine permit requirements."""

from __future__ import annotations

from typing import Any

from ai.llm_client import LLMClient
from ai.prompt_templates import build_permit_classification_prompt


class AIDecisionAgent:
    """Determines permit type and field requirements."""

    def __init__(self, llm_client: LLMClient) -> None:
        self.llm_client = llm_client

    def decide(
        self,
        permit_request: dict[str, Any],
        jurisdiction: dict[str, Any],
    ) -> dict[str, Any]:
        """Return a structured permit decision."""
        prompt = build_permit_classification_prompt(
            project_type=permit_request["project_type"],
            city=jurisdiction["jurisdiction"],
        )
        return self.llm_client.ask(
            prompt=prompt,
            permit_request=permit_request,
            jurisdiction=jurisdiction,
        )
