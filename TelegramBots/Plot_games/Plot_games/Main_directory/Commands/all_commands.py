from aiogram.types import BotCommand


bot_commands = [
    BotCommand(command='start', description='start bot'),
    BotCommand(command='language', description='choose language only for games'),
    BotCommand(command='start_game', description='choose and start the game')
]