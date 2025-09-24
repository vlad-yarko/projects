import snscrape.modules.twitter as sntwitter


scraper = sntwitter.TwitterSearchScraper('KANYEWEST')

for i in scraper.get_items():
    print(i)

