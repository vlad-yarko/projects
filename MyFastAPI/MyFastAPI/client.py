from requests import get

url = 'http://127.0.0.1:8000'

params = {
    'message': 'HELL YEAAAHHH'
}


response1 = get(url=url, params=params)
response2 = get(url=url)


print(response1.text)
print(response2.text)