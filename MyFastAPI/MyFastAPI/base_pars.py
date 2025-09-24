from bs4 import BeautifulSoup
from requests import request

# html = '''
# <div class="product">
#     <span class="price">100 грн</span>
# </div>'''
#
# soup = BeautifulSoup(html, 'html.parser')
# price = soup.find('span', class_="price").text
# print(price)
#
# print(type(price))


html = request(method='GET', url='https://quotes.toscrape.com/')
# print(html.text)

soup = BeautifulSoup(html.text, 'html.parser')
# quotes = soup.find_all("span", class_='text')
# authors = soup.find_all('small', class_='author')
#
# # for quote in quotes:
# #     print(quote)
#
# div_of_info = soup.find_all('div', class_='quote')
# # print(div_of_info)
# for div in div_of_info:
#     print(div.find('span', class_='text').text)


quotes = soup.select('div.quote')

for quote in quotes:
    text = quote.select_one("span.text").text
    tags = [tag.text for tag in quote.select()]