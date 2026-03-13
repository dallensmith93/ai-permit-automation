"""Utilities for mapping request data onto parsed form fields."""

from __future__ import annotations

from typing import Any


class FormFiller:
    """Fills forms dynamically using parsed field mappings."""

    def fill(
        self,
        required_fields: list[str],
        form_mapping: dict[str, str],
        permit_request: dict[str, Any],
    ) -> dict[str, dict[str, str]]:
        """Return selector and value pairs for the permit submission."""
        payload: dict[str, dict[str, str]] = {}
        for field_name in required_fields:
            payload[field_name] = {
                "selector": form_mapping[field_name],
                "value": str(permit_request.get(field_name, "")),
            }
        return payload
