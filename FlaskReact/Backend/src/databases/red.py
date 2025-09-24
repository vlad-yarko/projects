from redis.asyncio import Redis


async def create_redis_client():
    return Redis(host='localhost', port=6379, db=0)
