from pyrogram.filters import chat, media_group, photo, video
from pyrogram import Client
from pyrogram.types import Message

from src.telegram.api_dir.handlers.casual_italy_h.ci_patterns import make_product


def reg_c(app):
    @app.on_message(chat('casual_italy_test') & media_group)
    async def get_post_group(client: Client, message: Message):
        if message.caption is not None:
            text = message.caption
            p = message.photo.file_id
        try:
            await make_product(message_id=message.id, text=text, photo=p)
        except UnboundLocalError:
            pass

    @app.on_message(chat('casual_italy_test') & photo)
    async def get_post_photo(client: Client, message: Message):
        text = message.caption
        p = message.photo.file_id
        await make_product(message_id=message.id, text=text, photo=p)

    @app.on_message(chat('casual_italy_test') & video)
    async def get_post_video(client: Client, message: Message):
        text = message.caption
        p = 'No photo'
        await make_product(message_id=message.id, text=text, photo=p)
