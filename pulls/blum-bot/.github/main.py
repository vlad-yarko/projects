from requests import get


def get_api_blum():
    # headers = {
    #     'Authorization': 'Bearer ' + 'eyJhbGciOiJ',
    #     'Accept': 'application/json',
    #     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0'
    # }
    url = 'https://game-domain.blum.codes/api/v1/user/balance'
    # url = 'https://telegram.blum.codes/'
    # headers = {
    #     'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    #     'Cookie': '_ga=GA1.1.981730340.1741084578; ph_phc_BRc1h2D59fSOcdqTMCEzfNiMgEL5jTG630JBQWC5CnH_posthog=%7B%22distinct_id%22%3A%22019560ba-459d-73a3-8116-ba9c2fb0a8e0%22%2C%22%24sesid%22%3A%5B1741088438034%2C%22019560ba-459b-740a-83bd-519a57166b39%22%2C1741084575130%5D%7D; _ga_8P9TCE0QPG=GS1.1.1741084578.1.1.1741088440.0.0.0',
    #     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0'
    # }
    headers = {
        'Authorization': 'Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJoYXNfZ3Vlc3QiOmZhbHNlLCJ0eXBlIjoiQUNDRVNTIiwiaXNzIjoiYmx1bSIsInN1YiI6IjQ4MTBhMjAwLTljZDctNDE5OS04MDYzLTc0MWQwYzZkODgxMSIsImV4cCI6MTc0MTA5MjAzNywiaWF0IjoxNzQxMDg4NDM3fQ.H4R0YqRPxJ-KTRe9csLiyPFvPfK0ukHRirDn0n-11AY',
        'Accept': 'application/json',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0'
    }
    response = get(url, headers=headers)
    print(response.json())


get_api_blum()
