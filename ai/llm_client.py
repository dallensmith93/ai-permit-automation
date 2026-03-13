"""Client abstraction for LLM requests with deterministic local decisions."""

from __future__ import annotations

from typing import Any


class LLMClient:
    """A deterministic stand-in for permit classification logic."""

    def ask(
        self,
        prompt: str,
        permit_request: dict[str, Any],
        jurisdiction: dict[str, Any],
    ) -> dict[str, Any]:
        """Return a structured decision response."""
        project_type = permit_request.get("project_type", "").lower()
        jurisdiction_name = jurisdiction["jurisdiction"]
        default_fields = list(jurisdiction.get("default_required_fields", []))

        if "solar" in project_type:
            permit_type = jurisdiction.get("solar_permit_type", "Solar Permit")
            required_fields = jurisdiction.get("solar_required_fields", default_fields)
        elif "roof" in project_type:
            permit_type = "Roofing Permit"
            required_fields = default_fields
        else:
            permit_type = jurisdiction.get("default_permit_type", "General Building Permit")
            required_fields = default_fields

        return {
            "permit_type": permit_type,
            "required_fields": required_fields,
            "llm_summary": (
                f"Simulated LLM selected '{permit_type}' for {jurisdiction_name} "
                f"based on project type '{permit_request.get('project_type', 'Unknown')}'."
            ),
            "prompt_used": prompt,
        }
