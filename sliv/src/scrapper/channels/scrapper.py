import asyncio

from pyrogram.client import Client

from src.config import settings


app = Client(
    name="channel_scrapper",
    api_hash=settings.API_HASH,
    api_id=settings.API_ID
)


async def scrap(chanel_id: int, chat_id: int):
    async with app:
        async for message in app.get_chat_history(chanel_id, limit=0):
            asyncio.sleep(1)
            try:
                if message.text:
                    await app.send_message(chat_id, message.text)

                # 3. если документ
                elif message.document:
                    await app.send_document(
                        chat_id,
                        message.document.file_id,
                        caption=message.caption or ""
                    )
                print("SUCCESS")
                    
                # # 2. если фото
                # elif message.photo:
                #     await app.send_photo(
                #         chat_id,
                #         message.photo.file_id,
                #         caption=message.caption or ""
                #     )

                # # 4. если видео
                # elif message.video:
                #     await app.send_video(
                #         chat_id,
                #         message.video.file_id,
                #         caption=message.caption or ""
                #     )

                # # 5. если аудио/voice
                # elif message.audio:
                #     await app.send_audio(
                #         chat_id,
                #         message.audio.file_id,
                #         caption=message.caption or ""
                #     )
                # elif message.voice:
                #     await app.send_voice(
                #         chat_id,
                #         message.voice.file_id,
                #         caption=message.caption or ""
                #     ).text:
                #     await app.send_message(chat_id, message.text)

            except Exception as e:
                print(f"EEE {str(e)}")


async def get_id(app, url: str):
    # async with app:
    chat = await app.get_chat(url)
    return chat.id
