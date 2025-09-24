from cloudscraper import create_scraper

scraper = create_scraper()

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
}

data = scraper.get(
    url='https://nitter.net/kanyewest',
    headers=headers
)

print(data.text)
