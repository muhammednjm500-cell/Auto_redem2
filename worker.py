import os
import logging
from playwright.async_api import async_playwright
import config

logger = logging.getLogger("bot_worker")

async def execute_browser_redeem(user_id: str, reward_code: str):
    if not os.path.exists(config.SESSION_FILE):
        logger.error("Session file not found.")
        return False

    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True, args=["--no-sandbox", "--disable-dev-shm-usage"])
            context = await browser.new_context(storage_state=config.SESSION_FILE)
            page = await context.new_page()

            await page.goto(config.TARGET_URL, wait_until="networkidle", timeout=30000)

            if "login" in page.url.lower():
                logger.error("Session expired.")
                await browser.close()
                return False

            await page.fill(config.SELECTOR_USER_INPUT, user_id)
            await page.fill(config.SELECTOR_CODE_INPUT, reward_code)
            await page.click(config.SELECTOR_SUBMIT_BTN)
            
            await page.wait_for_timeout(3000)
            await context.storage_state(path=config.SESSION_FILE)
            await browser.close()
            
            logger.info(f"Redeem completed for user {user_id}")
            return True
    except Exception as e:
        logger.error(f"Browser automation error: {e}")
        return False
