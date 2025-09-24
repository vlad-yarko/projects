from requests import get
from random import randint
num = randint(1, 100)
url_api = 'http://numbersapi.com/'
params = {'callback': 'showNumber'}
response = get(url=url_api + str(num) + '/year')
print(response.status_code)
print(response.text)