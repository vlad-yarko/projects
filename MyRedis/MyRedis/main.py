from redis import Redis


redis = Redis(
    host='localhost',
    port=6379,
    db=0
)

print(redis.lrange('name:2', 0, -1))



redis.close()
