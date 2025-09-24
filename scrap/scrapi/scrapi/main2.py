import tweepy

# Введи свої ключі
api_key = "1M0V3RFJWR0oVmDgjyVgFoXML"
api_secret = "ehEEe7csF3KO9giuFGcFzt2ZmY8BqnJOPkITzIm6ukx6kMjx1l"
access_token = "1894756670309310464-vDMmCDpqjoXgD0wOrYpMamqfuflWcF"
access_token_secret = "S5qlPkjW1bnLPvdaRsXL5HYN5qqbYK1WA4C1u6S3thpfx"


auth = tweepy.OAuthHandler(api_key, api_secret)
auth.set_access_token(access_token, access_token_secret)
api = tweepy.API(auth)


user = "elonmusk"
tweets = api.user_timeline(screen_name=user, count=5, tweet_mode="extended")

for tweet in tweets:
    print(tweet.full_text)
