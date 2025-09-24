import requests
from json import loads


def temperature(city, units):
    url_api = 'https://api.openweathermap.org/data/2.5/weather'
    params = {'q': city, 'appid': '7c040fbd0a9fa81ee820707881d3a43f', 'units': units}
    response = requests.get(url=url_api, params=params)
    json_response = loads(response.text)
    print(f'Now in your city temperature is {json_response['main']['temp']}')


temperature(*input().split())
