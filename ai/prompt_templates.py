"""Prompt templates used by AI-assisted agents."""

from __future__ import annotations


def build_permit_classification_prompt(project_type: str, city: str) -> str:
    """Build the permit-classification prompt."""
    return f"""
You are a permit expert.

Determine which permit type is required.

Project Type:
{project_type}

City:
{city}

Return JSON with permit_type and required_fields.
""".strip()


def build_form_interpretation_prompt(city: str, permit_type: str) -> str:
    """Build the form-interpretation prompt."""
    return f"""
Interpret the permit portal form for {city}.
Match visible inputs to the permit requirements for {permit_type}.
Return a JSON object mapping requirement names to CSS selectors.
""".strip()
