import requests


bearer_token = "AAAAAAAAAAAAAAAAAAAAAL5NzgEAAAAAVH2XI7uzCvBmohPh8GFm1dtpjV8%3DBZgalumNIgYnM7ei8op9CvSrZmFdGg8wJ0XKV6OTRVsxfyTfF6"


username = "elonmusk"
url = f"https://api.twitter.com/2/users/by/username/{username}"
headers = {"Authorization": f"Bearer {bearer_token}"}
response = requests.get(url, headers=headers).json()
user_id = response.get("data", {}).get("id")

if user_id:
    url = f"https://api.twitter.com/2/users/{user_id}/tweets"
    response = requests.get(url, headers=headers).json()
    tweets = response.get("data", [])

    for tweet in tweets[:5]:
        print(tweet["text"])
else:
    print("Не вдалося отримати ID користувача")
