from requests import get
from config import TOKEN
api = f'https://api.telegram.org/bot{TOKEN}/getMe'

response = get(api)

print(response.text)