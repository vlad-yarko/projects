from aiohttp import ClientSession
import asyncio

URL = "https://x.com/KANYEWEST"
USERNAME = "KANYEWEST"

# headers = {
#     "Accept": "application/json, text/javascript, */*; q=0.01",
#     "Referer": f"https://twitter.com/{username}",
#     "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_12_6) AppleWebKit/603.3.8 (KHTML, like Gecko) Version/10.1.2 Safari/603.3.8",
#     "X-Twitter-Active-User": "yes",
#     "X-Requested-With": "XMLHttpRequest",
#     "Accept-Language": "en-US",
# }

# headers = {
#     "Accept": "application/json, text/javascript, */*; q=0.01",
#     "Referer": f"https://x.com/{USERNAME}",
#     "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_12_6) AppleWebKit/603.3.8 (KHTML, like Gecko) Version/10.1.2 Safari/603.3.8",
#     "X-Twitter-Active-User": "yes",
#     "X-Requested-With": "XMLHttpRequest",
#     "Accept-Language": "en-US",
# }

headers = {
    "X-Requested-With": "XMLHttpRequest",
    "Referer": f"https://x.com/{USERNAME}",
    'User-Agent': 'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Mobile Safari/537.36',
    'sec-ch-ua': 'Not(A:Brand";v="99", "Google Chrome";v="133", "Chromium";v="133',
    'sec-ch-ua-mobile': '?1',
    'sec-ch-ua-platform': 'Android',
    'upgrade-insecure-requests': '1',

}


async def parse():
    while True:
        async with ClientSession() as session:
            async with session.get(url=URL, headers=headers) as response:
                print(response.status)
                if response.status == 200:
                    # print(response)
                    print('OK')
                else:
                    print('Error')
        await asyncio.sleep(1)


asyncio.run(parse())