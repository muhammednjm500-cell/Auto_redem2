import asyncio
from playwright.async_api import async_playwright
import config

async def save_auth_session():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()

        await page.goto(config.TARGET_URL)
        input("Press Enter after logging in...")

        await context.storage_state(path=config.SESSION_FILE)
        await browser.close()

if __name__ == "__main__":
    asyncio.run(save_auth_session())
