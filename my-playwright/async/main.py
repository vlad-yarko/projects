import asyncio

from playwright.async_api import async_playwright


async def fetch_data():
    async with async_playwright() as p:
        browser = await p.firefox.launch(headless=False)
        
        page = await browser.new_page()
        await page.goto("https://www.olx.ua/uk/")
        
        await page.screenshot(path="tab.png")
        print(await page.content())
        await page.wait_for_timeout(5000)

        await browser.close()


asyncio.run(fetch_data())
