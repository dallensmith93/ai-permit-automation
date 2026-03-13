"""Submits permit data through the automation layer."""

from __future__ import annotations

from typing import Any

from automation.browser_manager import BrowserManager
from automation.form_filler import FormFiller


class PermitFilerAgent:
    """Handles the end-to-end permit filing sequence."""

    def __init__(
        self,
        browser_manager: BrowserManager,
        form_filler: FormFiller,
    ) -> None:
        self.browser_manager = browser_manager
        self.form_filler = form_filler

    async def file(
        self,
        permit_request: dict[str, Any],
        jurisdiction: dict[str, Any],
        permit_decision: dict[str, Any],
        form_parser_agent: Any,
    ) -> dict[str, Any]:
        """Open the permit portal, fill the form, and submit it."""
        browser_type = jurisdiction.get("browser", "chromium")
        async with self.browser_manager.session(browser_type=browser_type) as client:
            portal = await client.open_portal(jurisdiction)
            page_fields = await client.inspect_form(portal)
            form_mapping = form_parser_agent.parse(
                page_fields=page_fields,
                required_fields=permit_decision["required_fields"],
            )
            payload = self.form_filler.fill(
                required_fields=permit_decision["required_fields"],
                form_mapping=form_mapping,
                permit_request=permit_request,
            )
            return await client.submit_form(
                portal=portal,
                filled_payload=payload,
                permit_type=permit_decision["permit_type"],
                jurisdiction=jurisdiction["jurisdiction"],
            )
