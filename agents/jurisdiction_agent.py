"""Determines the jurisdiction and permit portal for a project."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class JurisdictionAgent:
    """Resolves permit requirements using local rule definitions."""

    def __init__(self, rules_path: Path) -> None:
        self.rules_path = rules_path
        self.rules = self._load_rules()

    def _load_rules(self) -> dict[str, Any]:
        with self.rules_path.open("r", encoding="utf-8") as handle:
            return json.load(handle)

    def resolve(self, permit_request: dict[str, Any]) -> dict[str, Any]:
        """Return the jurisdiction record that matches the project address."""
        project_address = permit_request.get("project_address", "").lower()

        for rule in self.rules.get("jurisdictions", []):
            city_tokens = [token.lower() for token in rule.get("match_tokens", [])]
            if any(token in project_address for token in city_tokens):
                return rule

        return self.rules["default"]
