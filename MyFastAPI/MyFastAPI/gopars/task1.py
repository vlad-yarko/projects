from asyncio import gather, run
from base import Url
from bs4 import BeautifulSoup

#В файл записується не повна назва, бо щоб дістати повну треба переходити до опису книжки, але мені було лінь


class Task1(Url):
    def parse_data(self):
        soup = BeautifulSoup(self.html, 'lxml')
        bookss = soup.find_all('li', class_='col-xs-6 col-sm-4 col-md-3 col-lg-3')
        items = []
        for book in bookss:
            good_book = book.find('p', class_='star-rating Five')
            if good_book:
                title = book.find('h3').text
                items.append(title)
        with open('task1.txt', 'a', encoding='utf-8') as file:
            for t in items:
                file.write(t + '\n')


async def get_books():
    tasks = [Task1(
        url=f'https://books.toscrape.com/catalogue/category/books_1/page-{i}.html'
    ).get() for i in range(1, 51)]
    bookss = await gather(*tasks)
    return bookss


books = run(get_books())

for bookk in books:
    bookk.parse_data()
