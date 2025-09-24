import asyncio

from playwright.async_api import async_playwright, TimeoutError, expect


email_field_class = "inputtext _55r1 inputtext _1kbt inputtext _1kbt"
email_field_input_type = "text"
email_field_name = "email"
email_field_aria_label = "Електронна адреса або номер телефону"

password_field_class = "inputtext _55r1 inputtext _9npi inputtext _9npi"
password_field_input_type = "password"
password_field_name = "pass"
password_field_aria_label = "Пароль"

login_button_class = "_42ft _4jy0 _52e0 _4jy6 _4jy1 selected _51sy"
login_button_id = "loginbutton"


email_value = "afdsdlf@gmail.com"
password_value = "fdasfsa1434dfs"


async def login_facebook() ->  None:
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        await context.tracing.start(screenshots=True, snapshots=True, sources=True)
        
        page = await context.new_page()
        await page.set_viewport_size({"width": 500, "height": 500})
        page.set_default_timeout(40000)
        page.set_default_navigation_timeout(40000)
        
        try:
            await page.goto("https://www.facebook.com/login")

            email_field = page.locator(f'xpath=//input[@class="{email_field_class}" and @type="{email_field_input_type}" and @name="{email_field_name}" and @aria-label="{email_field_aria_label}"]')        
            password_field = page.locator(f'input[class="{password_field_class}"][type="{password_field_input_type}"][name="{password_field_name}"][aria-label="{password_field_aria_label}"]')
            login_button = page.locator(f'button#{login_button_id}[class="{login_button_class}"]')
            
            # Assertions
            await expect(email_field).to_be_visible()
            await expect(password_field).to_have_attribute("name", "pass")
            await expect(login_button).to_have_text("Увійти")
            
            await email_field.fill(email_value)
            await password_field.type(password_value)
            await login_button.click()
            
        except TimeoutError:
            print('TIME OUT')
        except AssertionError:
            print("ASSERTION")
        finally:
            # await page.wait_for_timeout(1000000)
            await page.close()
            await context.tracing.stop(path="tracing.zip")
            await browser.close()


asyncio.run(login_facebook())
