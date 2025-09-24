import snscrape.modules.twitter as sntwitter


scraper = sntwitter.TwitterSearchScraper('from:KANYEWEST')

for i in scraper.get_items():
    print(vars(i))
    break
