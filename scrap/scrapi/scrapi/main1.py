import snscrape.modules.twitter as sntwitter

query = "from:elonmusk"
tweets = []

for tweet in sntwitter.TwitterSearchScraper(query).get_items():
    if len(tweets) >= 5:
        break
    tweets.append(tweet.content)

for tweet in tweets:
    print(tweet)
