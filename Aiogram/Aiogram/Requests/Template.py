import requests

url_api = 'https://www.google.com/search'
params = {'q': 'funny + cats', 'rlz': '1C1GCEA_enUA1115UA1115'}
data = requests.get(url_api, params=params)
done_data = data.json()

