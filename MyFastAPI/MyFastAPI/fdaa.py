from bs4 import BeautifulSoup
from requests import request


html = request(method='GET', url='https://quotes.toscrape.com/')


soup = BeautifulSoup(html.text, 'html.parser')


class GetQuote:
    def __init__(self, text):
        self.text = text
        self.quotes = [quote for quote in soup.find_all('span', class_='text')]

    def get_quote(self, ind):
        return self.quotes[ind]


quotes = GetQuote(text=html.text)

print(quotes.get_quote(4).text)