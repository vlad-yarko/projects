import asyncio

from src.bot.bot import bot
from src.scrapper.channels.scrapper import scrap, get_id, app


URL = "https://t.me/+VxQx0EQlEJZkOGE6"
CHANEL_ID = -1001678968999 # -1001678968999
MY_ID = 5169473632


async def main():
    # async with bot:
    await scrap(CHANEL_ID, MY_ID)


# async def get():
#     async with app:
#         id = await get_id(app, URL)
#         print("Channel ID:", id)


loop = asyncio.get_event_loop()
loop.run_until_complete(main())
# loop.run_until_complete(get())
