from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram_python_hub_studio.Bottomns.inline import creator
from aiogram_python_hub_studio.Bottomns.no_inline import loc_and_phnum

special_router = Router()


@special_router.message(F.video)
async def send_video(message: Message):
    await message.answer_video(message.video.file_id)


@special_router.message(F.audio)
async def send_audio(message: Message):
    await message.answer_audio(message.audio.file_id)


@special_router.message(F.animation)
async def send_gif(message: Message):
    await message.answer_animation(message.animation.file_id)


@special_router.message(F.voice)
async def send_voice_message(message: Message):
    await message.answer_voice(message.voice.file_id)


@special_router.message(F.video_note)
async def send_voice_note_message(message: Message):
    await message.answer_video_note(message.video_note.file_id)


@special_router.message(F.document)
async def send_document(message: Message):
    await message.answer_document(message.document.file_id)


@special_router.message(F.sticker)
async def send_sticker(message: Message):
    await message.answer_sticker(message.sticker.file_id)


@special_router.message(F.contact)
async def send_contact(message: Message):
    await message.answer_contact(phone_number=message.contact.phone_number,
                                 first_name=message.contact.first_name,
                                 last_name=message.contact.last_name)
    await message.answer(f"""
{message.contact.first_name}'s phone number is:
{message.contact.phone_number}
""")


@special_router.message(F.text == 'see creator')
async def send_text_message(message: Message):
    await message.answer("This is my creator", reply_markup=creator)


@special_router.message(F.text == 'my information')
async def yep(message: Message):
    await message.answer("You can see information about you", reply_markup=loc_and_phnum)


@special_router.message(F.location)
async def location(message: Message):
    await message.answer_location(latitude=message.location.latitude,
                                  longitude=message.location.longitude)


@special_router.message(F.text)
async def all_messages(message: Message):
    print(message.text)
    await message.answer(message.text)