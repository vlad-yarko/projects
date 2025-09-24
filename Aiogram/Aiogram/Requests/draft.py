import requests
# Строка запроса: https://www.google.com/search?q=funny+cats&rlz=1C1GCEA_enUA1115UA1115
url_api = 'https://www.google.com/search'
params = {'q': 'funny + cats', 'rlz': '1C1GCEA_enUA1115UA1115'}
data = requests.get(url_api, params=params)

content = data.text
print(content)
print(data.headers)