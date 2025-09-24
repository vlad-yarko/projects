import asyncio

from playwright.async_api import async_playwright, TimeoutError


signup_button_class = "css-146c3p1 r-bcqeeo r-qvutc0 r-37j5jr r-q4m81j r-a023e6 r-rjixqe r-b88u0q r-1awozwy r-6koalj r-18u37iz r-16y2uox r-1777fci"
# signup_button_class = "css-175oi2r r-sdzlij r-1phboty r-rs99b7 r-lrvibr r-ywje51 r-184id4b r-13qz1uu r-2yi16 r-1qi8awa r-3pj75a r-1loqt21 r-o7ynqc r-6416eg r-1ny4l3l"
signup_button_style = ""


async def signup_x() ->  None:
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        
        page.set_default_timeout(40000)
        page.set_default_navigation_timeout(40000)
        
        try:
            await page.goto("https://x.com/i/flow/signup")
            
            signup_button = page.locator(f'xpath=//button[@role="button" and @class="{signup_button_class}" and @style="{signup_button_style}"]')
            await signup_button.click()
            
        except TimeoutError:
            print('TIME OUT')
        finally:
            await page.wait_for_timeout(10000)
            await page.close()
            await browser.close()


asyncio.run(signup_x())
