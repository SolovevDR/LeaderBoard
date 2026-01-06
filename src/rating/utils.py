from redis import asyncio as aioredis

from rating.scheme import CategoryInfo, UserInfo


def mapped_user_info_rating(
    user_rating: list[UserInfo], users_info: list[UserInfo]
) -> list[UserInfo]:
    result = []
    for index, value in enumerate(user_rating):
        result.append(
            UserInfo(
                id=value.id,
                login=users_info[index].login,
                email=users_info[index].email,
                score=value.score
            )
        )
    return result


async def add_category_rating(
    client: aioredis.Redis, owner_id: int, category: str, score: int
) -> None:
    await client.zincrby(category, score, f"{owner_id}")
    await client.zincrby("categories", 1, category)


async def select_top_categories(
    client: aioredis.Redis, first_index: int, last_index: int
) -> list[CategoryInfo]:
    result = await client.zrange(
        "categories", first_index, last_index, withscores=True, desc=True
    )
    result = [CategoryInfo(category=i[0], score=i[1]) for i in result]
    return result


async def select_total_categories(client: aioredis.Redis) -> int:
    result = await client.zcard("categories")
    return result


async def select_top_category(
    client: aioredis.Redis, category: str, first_index: int, last_index: int
) -> (list[UserInfo], list[int]):
    result = await client.zrange(
        category, first_index, last_index, withscores=True, desc=True
    )
    user_rating = []
    ids = []
    for i in result:
        user_rating.append(UserInfo(score=i[1], id=int(i[0])))
        ids.append(int(i[0]))
    return user_rating, ids


async def select_total_user_in_category(client: aioredis.Redis, category: str) -> int:
    result = await client.zcard(category)
    return result
