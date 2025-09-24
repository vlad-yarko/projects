from asyncio import run

# from src.telegram.main import start_bot_app
from src.telegram.bot_app import start_bot_app


run(start_bot_app())
