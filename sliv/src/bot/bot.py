from pyrogram.client import Client

from src.config import settings


bot = Client(
    "scrapper_bot",
    bot_token=settings.BOT_TOKEN,
    api_hash=settings.API_HASH,
    api_id=settings.API_ID
)
