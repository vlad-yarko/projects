import asyncio
from aiohttp import ClientSession


BASE_URL = "https://api.olx.ba/"
#

async def fetch():
    async with ClientSession(base_url=BASE_URL) as session:
        async with session.post(
                url="auth/login",
                json={
                    "username": "test@olx.ba",
                    "password": "password",
                    "device_name": "integration"
                }
            ) as response:
            print(response.status)
            data = await response.json()
            print(data)


asyncio.run(fetch())
