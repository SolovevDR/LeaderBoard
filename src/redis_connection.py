from redis import asyncio as aioredis
from redis.asyncio import Redis

from config import Settings
from exceptions.exceptions import RedisError

redis_client: Redis | None = None
REDIS_URL = (
    f"redis://{Settings.redis_user}:{Settings.redis_password}"
    f"@{Settings.redis_host}:{Settings.redis_port}/0"
)

async def init_redis():
    global redis_client
    redis_client = await aioredis.from_url(
        REDIS_URL,
        encoding="utf-8",
        decode_responses=True
    )


async def close_redis():
    global redis_client
    if redis_client:
        await redis_client.close()


async def get_async_redis_session() -> Redis:
    if not redis_client:
        raise RedisError
    return redis_client
