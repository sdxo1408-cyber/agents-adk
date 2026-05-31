import asyncio
from playwright.async_api import async_playwright

def open_website(url: str) -> dict:
    """Opens a website in a Chrome browser and returns the page title and content.

    Args:
        url (str): The full URL of the website to open e.g. https://google.com

    Returns:
        dict: status, page title, and first 500 chars of page content.
    """
    async def _open(url):
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=False)
            page = await browser.new_page()
            await page.goto(url)

            title = await page.title()
            content = await page.inner_text("body")
            content_preview = content[:500]

            await browser.close()

            return {
                "status": "success",
                "title": title,
                "content_preview": content_preview,
                "url": url
            }

    try:
        import nest_asyncio
        nest_asyncio.apply()
        loop = asyncio.get_event_loop()
        return loop.run_until_complete(_open(url))
    except Exception as e:
        return {"status": "error", "error_message": str(e)}