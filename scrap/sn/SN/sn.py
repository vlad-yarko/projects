import snscrape.modules.twitter as sntwitter

tweets = sntwitter.TwitterUserScraper("kanyewest").get_items()
tweet = next(tweets)
print(tweet.content)
