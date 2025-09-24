import requests

that_one_site = requests.Session()

response = that_one_site.get(url)

ask = that_one_site.post(url)
