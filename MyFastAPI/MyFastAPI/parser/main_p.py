from aiohttp import ClientSession
from asyncio import gather, run
from bs4 import BeautifulSoup


async def simple_get(url, params=None):
    if params is None:
        params = {}
    async with ClientSession() as session:
        async with session.get(url=url, headers=
        {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5",
        "Connection": "keep-alive"
        }, params=params) as response:
            if response.status == 200:
                return await response.text()
            return response.status


urls = (
    # 'http://127.0.0.1:8000/html',
    'https://scrapingclub.com/exercise/list_basic/',
)

base_url = "https://scrapingclub.com"


async def main():
    tasks = (simple_get(
        url=f"{base_url}/exercise/list_basic/",
        params={
            'page': i
        }
    ) for i in range(1, 7))
    pages = []
    results = await gather(*tasks)
    for result in results:
        pages.append(result)
    return pages


html = run(main())

card_urls = []


for page in html:
    soup = BeautifulSoup(page, 'lxml')
    cards = soup.find_all('div', class_='w-full rounded border')
    for card in cards:
        card_url = card.find('a').get('href')
        card_urls.append(card_url)

# print(card_urls)


async def all_data():
    tasks = (simple_get(url=f'{base_url}{url}') for url in card_urls)
    results = await gather(*tasks)
    full_data = {}
    for ind, res in enumerate(results, start=1):
        res_soup = BeautifulSoup(res, 'lxml')
        d = res_soup.find('div', class_='p-6')
        price = d.find('h4', class_='my-4 card-price').text
        title = d.find('h3', class_='card-title').text
        imp_path = res_soup.find('img').get('src')
        description = d.find('p', class_='card-description').text
        key = 'card' + str(ind)
        full_data[key] = {
            'title': title,
            'price': price,
            'description': description,
            'img': imp_path
        }
    return full_data


data = run(all_data())


for card in data:
    print(data[card])
