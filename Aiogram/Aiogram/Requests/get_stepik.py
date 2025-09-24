from requests import get
import webbrowser
url_api = 'https://stepik.org/lesson/508939/step/10'
params = {'unit': '501049'}
response = get(url_api, params=params)
with open('stepik.html', 'w', encoding='utf-8') as file:
    print(response.text, file=file)

webbrowser.open('stepik.html')