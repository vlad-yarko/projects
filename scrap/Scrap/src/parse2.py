from tweepy import Client


BEARER_TOKEN = "AAAAAAAAAAAAAAAAAAAAAL5NzgEAAAAAVH2XI7uzCvBmohPh8GFm1dtpjV8%3DBZgalumNIgYnM7ei8op9CvSrZmFdGg8wJ0XKV6OTRVsxfyTfF6"


client = Client(bearer_token=BEARER_TOKEN)

username = "KANYEWEST"
user = client.get_user(username=username, user_fields=["id"])
user_id = user.data.id

tweets = client.get_users_tweets(id=user_id, max_results=5)

for tweet in tweets.data:
    print(tweet.text)