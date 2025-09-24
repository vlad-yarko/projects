import asyncio

from playwright.async_api import async_playwright, TimeoutError


async def login_facebook() ->  None:
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        await context.tracing.start(screenshots=True, snapshots=True, sources=True)
        
        page = await context.new_page()
        await page.set_viewport_size({"width":  1000, "height": 1000})
        page.set_default_timeout(40000)
        page.set_default_navigation_timeout(40000)
        try:
            # check boxes
            await page.goto("https://demoqa.com/automation-practice-form")
            await page.check("#hobbies-checkbox-1", force=True)
            await page.check("#hobbies-checkbox-2", force=True)
            await page.wait_for_timeout(10000)
            
            # radio button
            await page.goto("https://demoqa.com/radio-button")
            await page.check("#impressiveRadio", force=True)
            await page.wait_for_timeout(10000)
            
            # dropdown
            await page.goto("https://demoqa.com/select-menu")
            await page.select_option("select#oldSelectMenu", ["1"])  
            
            await page.select_option("select#cars", ["volvo", "saab"])   
            await page.wait_for_timeout(10000)      
        except TimeoutError:
            print('TIME OUT')
        finally:
            await page.wait_for_timeout(10000)
            await page.close()
            await context.tracing.stop(path="tracing.zip")
            await browser.close()


asyncio.run(login_facebook())
