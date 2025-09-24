import tweepy

# Параметри для доступу до API Twitter (отримати їх можна на https://developer.twitter.com/)
consumer_key = 'YOUR_CONSUMER_KEY'
consumer_secret = 'YOUR_CONSUMER_SECRET'
access_token = 'YOUR_ACCESS_TOKEN'
access_token_secret = 'YOUR_ACCESS_TOKEN_SECRET'

# Авторизація та створення клієнта
auth = tweepy.OAuth1UserHandler(consumer_key, consumer_secret, access_token, access_token_secret)
api = tweepy.API(auth)

# Отримання останнього твітту
username = 'Vova22646111707'
tweet = api.user_timeline(screen_name=username, count=1)[0]
print(tweet.text)
