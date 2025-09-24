from aiogram.types import BotCommand

all_commands = [
    BotCommand(command='start', description='intro'),
    BotCommand(command='start_game', description='Start the game'),
    BotCommand(command='all_plots', description='see all games'),
    BotCommand(command='choose_game', description='choose game for start'),
    BotCommand(command='choose_language', description='choose language for the games')
]
