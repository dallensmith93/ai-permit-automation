"""Parses permit forms and maps required fields to selectors."""

from __future__ import annotations

from typing import Any


class FormParserAgent:
    """Inspects page field metadata and maps required fields."""

    def parse(
        self,
        page_fields: list[dict[str, Any]],
        required_fields: list[str],
    ) -> dict[str, str]:
        """Return field-to-selector mappings for required inputs."""
        normalized_fields = {
            field["name"].lower(): field["selector"] for field in page_fields
        }
        mapping: dict[str, str] = {}

        for field_name in required_fields:
            selector = normalized_fields.get(field_name.lower())
            if selector is not None:
                mapping[field_name] = selector

        missing_fields = sorted(set(required_fields) - set(mapping))
        if missing_fields:
            raise ValueError(f"Required fields not found on page: {missing_fields}")

        return mapping
