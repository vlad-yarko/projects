from pyrogram.types import Message
from pyrogram.filters import chat, video, photo, media_group
from pyrogram import Client


app = Client(
    name="my_app",
    api_hash="6e5d9a7b8f0663e2c9e3d97bb25a3f26",
    api_id="12170540"
)


@app.on_message(chat('yepyep2626') & media_group)
async def get_post_group(client: Client, message: Message):
    if message.caption is not None:
        print(message.caption)
        if not message.video:
            print(message.photo.file_id)
        else:
            print('Boo')





@app.on_message(chat('yepyep2626') & photo)
async def get_post_photo(client: Client, message: Message):
    print(message.caption)
    print(message.photo.file_id)





@app.on_message(chat('yepyep2626') &  video)
async def get_post_video(client: Client, message: Message):
    if message.caption is not None:
        print(message.caption)



app.run()



