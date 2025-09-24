import asyncio
import pprint
from aiohttp import ClientSession

URL = "https://www/ukrposhta.ua/ecom/0.0.1/doc"
URL = 'https://api.ukrposhta.ua/v2/searchSettlements'
BASE = "https://www.ukrposhta.ua/ecom/0.0.1/"


async def main():
    async with ClientSession() as session:
        payload = {
            "search": ""
        }
        async with session.post(url=f'{BASE}get_postoffices_by_postindex?pi=07401', json=payload) as response:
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

