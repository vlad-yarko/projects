import asyncio

from playwright.async_api import async_playwright, TimeoutError, expect, Response, Request
from logger import logger


# https://ep1.adtrafficquality.google/getconfig/sodar?sv=200&tid=gpt&tv=m202508110101&st=env


async def main() ->  None:
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        device = p.devices["Desktop Chrome"]
        context = await browser.new_context(**device)
        await context.tracing.start(screenshots=True, snapshots=True, sources=True)
        page = await context.new_page()
        page.set_default_timeout(40000)
        page.set_default_navigation_timeout(40000)
        try:
            # feature
            async def intercept_request(response: Response) -> None:
                # "https://tracking.olx-st.com/h/v2/"
                # logger.info(response.url)
                # logger.info("-----------------------------")
                # logger.info("-----------------------------")
                if "trader" in response.url: #https://trader.olxgroup.com/api/v2/uacc/trader/me/?market=olxua
                    print(response.url)
                    print(response.headers.get("content-type"))
                    # print(await response.json())
                    print("      ")
                    print("      ")
                # if "https://m.olx.ua/uk/list" in response.url:
                #     print(response.headers.get("content-type"))
                #     print("b")
                #     data = await response.text()
                #     print("a")
                # content_type = response.headers.get("content-type", "")
                # if "application/json" in content_type:
                #     # print(response.url)
                #     try:
                #         print(await response.json())
                #     except Exception:
                #         print(response.url)
                #     print("-----------------------")
            async def see_all_requests(request: Request):
                logger.info(request.url)
                logger.info("                      ")
                logger.info("                      ")
            # page.on("response", see_all_requests)
            # page.on("response", see_all_requests)
            page.on("request", see_all_requests)
            await page.goto("https://www.olx.ua/uk/list/q-кросівки/")
            await page.wait_for_timeout(20000) 
            # feature
        except TimeoutError:
            print('TIME OUT')
        except AssertionError:
            print("ASSERTION")
        finally:
            # await page.wait_for_timeout(1000000)
            await page.close()
            await context.tracing.stop(path="tracing.zip")
            await browser.close()


asyncio.run(main())
