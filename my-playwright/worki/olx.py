import asyncio

from playwright.async_api import async_playwright

# scroll_script = """
#     (async () => {
#         await new Promise(resolve => {
#             let totalHeight = 0;
#             const distance = 2000;
#             const timer = setInterval(() => {
#                 const scrollHeight = document.body.scrollHeight;
#                 window.scrollBy({ top: distance, behavior: "smooth" });
#                 totalHeight += distance;
#                 if (totalHeight >= scrollHeight) {
#                     clearInterval(timer);
#                     resolve();
#                 }
#             }, 2000);
#         });
#     })();
# """


scroll_script = """
    window.scrollTo({ top: document.body.scrollHeight, behavior: "smooth" });
"""


async def fetch_products() ->  None:
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        # iphone_12 = p.devices['iPhone 12'] # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
        desktop_chrome = p.devices["Desktop Chrome"] # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
        # context = await browser.new_context(**desktop_chrome) # pyright: ignore[reportUnknownArgumentType]
        # page = await context.new_page()
        # await page.goto("https://www.olx.ua/uk/", timeout=60000)
        # await context.storage_state(path="olx.json")
        # await page.close()
        # await context.close()
        context = await browser.new_context(storage_state="olx.json", **desktop_chrome)
        page = await context.new_page()
        try:
            await page.goto("https://www.olx.ua/d/uk/obyavlenie/krosvki-hoka-x-satisfy-clifton-ls-black-premium-IDXfEc2.html", wait_until="load") # wait_until="networkidle" wait_until="domcontentloaded"
            await page.evaluate(scroll_script)
            await page.wait_for_timeout(10000)
            html = await page.content()
            with open("olx-products.html", "w", encoding="utf-8") as file:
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
