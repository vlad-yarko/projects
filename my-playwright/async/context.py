import asyncio

from playwright.async_api import async_playwright


async def login_facebook() ->  None:
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        iphone_12 = p.devices['iPhone 12'] # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
        context = await browser.new_context(**iphone_12) # pyright: ignore[reportUnknownArgumentType]
        page = await context.new_page()
        # Some action to save in context
        await context.storage_state(path="context.json")
        await context.close()
        context = await browser.new_context(storage_state="context.json", **iphone_12) # pyright: ignore[reportUnknownArgumentType]
        await context.tracing.start(screenshots=True, snapshots=True, sources=True)
        page = await context.new_page()
        try:
            await page.goto("https://github.com/Vladislav-Yarko")
            await page.wait_for_timeout(6000)
        except TimeoutError:
            print('TIME OUT')
        finally:
            await page.wait_for_timeout(10000)
            await page.close()
            await context.tracing.stop(path="tracing.zip")
            await context.close()
            await browser.close()


asyncio.run(login_facebook())
