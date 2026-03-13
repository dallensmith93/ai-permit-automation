"""Playwright-compatible client with deterministic simulation support."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any
from uuid import uuid4

try:
    from playwright.async_api import async_playwright
except ImportError:  # pragma: no cover
    async_playwright = None


@dataclass
class PortalSession:
    """Represents the active portal form in simulation mode."""

    jurisdiction: str
    portal_url: str
    browser: str
    fields: list[dict[str, str]]


class PlaywrightClient:
    """Thin browser automation wrapper with a simulation fallback."""

    def __init__(self, browser_type: str = "chromium", headless: bool = True) -> None:
        self.browser_type = browser_type
        self.headless = headless
        self._playwright = None
        self._browser = None
        self._simulation_mode = async_playwright is None

    async def start(self) -> "PlaywrightClient":
        """Start a browser session or enter simulation mode."""
        if self._simulation_mode:
            return self

        self._playwright = await async_playwright().start()
        browser_launcher = getattr(self._playwright, self.browser_type)
        self._browser = await browser_launcher.launch(headless=self.headless)
        return self

    async def stop(self) -> None:
        """Close any active browser resources."""
        if self._browser is not None:
            await self._browser.close()
            self._browser = None
        if self._playwright is not None:
            await self._playwright.stop()
            self._playwright = None

    async def open_portal(self, jurisdiction: dict[str, Any]) -> PortalSession:
        """Open a portal definition for the resolved jurisdiction."""
        return PortalSession(
            jurisdiction=jurisdiction["jurisdiction"],
            portal_url=jurisdiction["permit_portal"],
            browser=jurisdiction.get("browser", self.browser_type),
            fields=jurisdiction["portal_fields"],
        )

    async def inspect_form(self, portal: PortalSession) -> list[dict[str, str]]:
        """Inspect form fields from the portal session."""
        return portal.fields

    async def submit_form(
        self,
        portal: PortalSession,
        filled_payload: dict[str, dict[str, str]],
        permit_type: str,
        jurisdiction: str,
    ) -> dict[str, Any]:
        """Submit the simulated permit form and return a receipt."""
        permit_id = f"{jurisdiction[:3].upper()}-{uuid4().hex[:8].upper()}"
        timestamp = datetime.now(UTC).isoformat()
        return {
            "permit_id": permit_id,
            "status": "SUCCESS",
            "jurisdiction": jurisdiction,
            "permit_type": permit_type,
            "portal_url": portal.portal_url,
            "browser": portal.browser,
            "submitted_at": timestamp,
            "submitted_fields": filled_payload,
            "result_page": {
                "title": f"{jurisdiction} Permit Submission Complete",
                "confirmation_message": "Permit submitted successfully in simulation mode.",
            },
        }
