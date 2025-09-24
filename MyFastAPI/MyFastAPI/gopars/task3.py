# Просто скрапинг данних з рандом сайту з піснями
# Скрипт можна запускати перед запуском http.server та додати запис в файл в parse_data


from base import Url
from bs4 import BeautifulSoup
from asyncio import run


class Task3(Url):
    def parse_data(self):
        soup = BeautifulSoup(self.html, 'lxml')
        data1 = soup.find_all('div', class_='list-group list-group-flush')
        songs = []
        for col in data1:
            songs_in_col = col.find_all('div', class_='col-sm-7')
            for song in songs_in_col:
                title = song.find('b').text
                songs.append(title)
        return songs


async def main():
    url = Task3(url='https://music-to-scrape.org/')
    await url.get(type='html')
    data = url.parse_data()
    print(data)


run(main())
