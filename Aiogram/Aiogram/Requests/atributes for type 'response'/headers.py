import requests
url_api = 'https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/btc.json'
data = requests.get(url_api)

headings = data.headers