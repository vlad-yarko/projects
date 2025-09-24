from json import loads
import requests
params = {'q': 'Kyiv', 'appid': '7c040fbd0a9fa81ee820707881d3a43f'}
url_api = 'https://api.openweathermap.org/data/2.5/weather'
response = requests.get(url_api, params=params)
response = loads(response.text)
print(response)

print(eval('10 + 5'))
prin