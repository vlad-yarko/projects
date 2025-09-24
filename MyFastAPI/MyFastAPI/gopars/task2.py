from base import Url
from asyncio import run
from json import dump

#Незнаю з якого ендпоїнту треба було брати аніме, знайшов якийсь де просто були якісь аніме


class Task2(Url):
    def parse_data(self):
        data = self.json.get('data')
        anime = {}
        for ind, i in enumerate(data, start=1):
            anime['anime' + str(ind)] = {
                'title': i.get('title'),
                'score': i.get('score')
            }
        with open('task2.json', 'w', encoding='utf-8') as file:
            dump(anime, file, indent=4)


async def main():
    url = Task2(url='https://api.jikan.moe/v4/top/anime?filter=bypopularity')
    await url.get(type='json')
    url.parse_data()


run(main())
