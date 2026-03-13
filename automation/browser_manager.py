"""Creates and manages browser lifecycle state."""

from __future__ import annotations

from contextlib import asynccontextmanager

from automation.playwright_client import PlaywrightClient


class BrowserManager:
    """Provides managed PlaywrightClient sessions."""

    @asynccontextmanager
    async def session(self, browser_type: str = "chromium", headless: bool = True):
        client = PlaywrightClient(browser_type=browser_type, headless=headless)
        await client.start()
        try:
            yield client
        finally:
            await client.stop()
