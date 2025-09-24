import asyncio
import pprint
from aiohttp import ClientSession


BASE = "https://dev.meest.com/"


async def main():
    async with ClientSession() as session:
        payload = {
            "search": ""
        }
        async with session.post(url=f'{BASE}oauth2/token', json=payload, headers={
            "Content-Type": 
            }) as response:
            print(response.status)
            return
            data = await response.json()
            # print(len(data))
            # o = 0
            # for i in data.get("data"):
            #     o += 1
            #     print(o)
            return data


pprint.pp(asyncio.run(main()), indent=4)

