import asyncio

from playwright.async_api import async_playwright

# scroll_script = """
#     window.scrollTo({ top: document.body.scrollHeight, behavior: "smooth" });
# """

#         window.scrollBy(0, scrollStep);
# 100 100
scroll_script = """
async () => {
    const delay = ms => new Promise(res => setTimeout(res, ms));
    const scrollStep = 800;
    const delayBetweenSteps = 575;

    while (window.scrollY + window.innerHeight < document.body.scrollHeight) {
        const nextScroll = window.scrollY + scrollStep;
        window.scrollTo({ top: nextScroll, behavior: "smooth" });
        await delay(delayBetweenSteps);
    }

    // Final scroll to absolute bottom
    window.scrollTo({ top: document.body.scrollHeight, behavior: "smooth" });
}
"""


async def fetch_products() ->  None:
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        # iphone_12 = p.devices['iPhone 12'] # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
        desktop_chrome = p.devices["Desktop Chrome"] # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
        # context = await browser.new_context(**desktop_chrome) # pyright: ignore[reportUnknownArgumentType]
        # page = await context.new_page()
        # await page.goto("https://shafa.ua/uk/", timeout=60000)
        # await context.storage_state(path="shafa.json")
        # await page.close()
        # await context.close()
        context = await browser.new_context(storage_state="shafa.json", **desktop_chrome) # pyright: ignore[reportUnknownArgumentType]
        page = await context.new_page()
        try:
            await page.goto("https://shafa.ua/uk/clothes?search_text=футболки") # wait_until="networkidle"
            await page.evaluate(scroll_script)
            print("dldlk")
            await page.wait_for_timeout(10000)
            html = await page.content()
            with open("olx-shafa.txt", "w", encoding="utf-8") as file:
                file.write(html)
            await page.wait_for_timeout(6000)
        except TimeoutError:
            print('TIME OUT')
        finally:
            await page.wait_for_timeout(10000)
            await page.close()
            await context.close()
            await browser.close()


async def fetch_product() -> None:
    pass


asyncio.run(fetch_products())
# asyncio.run(fetch_product())
