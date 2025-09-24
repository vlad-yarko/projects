import asyncio

from aiohttp import ClientSession


async def main():
    async with ClientSession() as session:
        async with session.get("http://localhost:8000/users/1", headers={
            'Authorization': 'abuba'
        }) as response:
            print(response.status)
            print(await response.json())


asyncio.run(main())
