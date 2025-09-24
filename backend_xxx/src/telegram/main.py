# Це чомусь не працює

import asyncio
from pyrogram import idle

from src.telegram.api_dir import tg_parser
from src.telegram.bot_app import start_bot_app


async def main():
    await start_bot_app()


if __name__ == '__main__':
    tg_parser.run()
    asyncio.run(main())
