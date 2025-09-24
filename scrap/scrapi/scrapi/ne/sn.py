import snscrape.modules.twitter as sntwitter

query = "from:elonmusk"  # юзернейм
tweets = list(sntwitter.TwitterUserScraper(query).get_items())
if tweets:
    print(tweets[0].content)
