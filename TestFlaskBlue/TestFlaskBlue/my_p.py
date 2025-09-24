from telethon import TelegramClient

# Введіть свої дані для авторизації:
api_id = 'your_api_id'
api_hash = 'your_api_hash'
phone_number = 'your_phone_number'

# Створюємо клієнта
client = TelegramClient('session_name', api_id, api_hash)

async def main():
    # Підключаємося
    await client.start(phone_number)

    # Отримуємо канал
    channel = await client.get_entity('channel_username')

    # Отримуємо повідомлення з каналу
    async for message in client.iter_messages(channel):
        print(message.sender_id, message.text)

client.loop.run_until_complete(main())
