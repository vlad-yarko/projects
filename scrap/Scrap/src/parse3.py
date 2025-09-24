from ntscraper import Nitter


scraper = Nitter()


tweets = scraper.get_tweets('KANYEWEST', mode='user', number=5)

print(tweets)