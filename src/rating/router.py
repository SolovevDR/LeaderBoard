from fastapi import Depends, Response, APIRouter
from redis import asyncio as aioredis
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_async_session
from depends.token import TokenInfo, check_user_token
from rating.crud import select_user
from rating.scheme import CategoryInfo, UsersRating, TopCategories
from rating.utils import (
    add_category_rating,
    select_top_category,
    mapped_user_info_rating,
    select_top_categories,
    select_total_categories,
    select_total_user_in_category
)
from redis_connection import get_async_redis_session
from user.scheme import StatusSuccess

router = APIRouter(prefix="/api/v1/rating", tags=["rating"])


@router.post("/", response_model=StatusSuccess)
async def post_category_rating(
    response: Response,
    value: CategoryInfo,
    authorization_info: TokenInfo = Depends(check_user_token),
    client: aioredis.Redis = Depends(get_async_redis_session),
):
    await add_category_rating(
        client=client,
        owner_id=authorization_info.user_id,
        category=value.category,
        score=value.score,
    )
    return StatusSuccess()


@router.get("/", response_model=UsersRating)
async def select_category_rating(
    category: str,
    first_index: int = 0,
    last_index: int = 10,
    client: aioredis.Redis = Depends(get_async_redis_session),
    session: AsyncSession = Depends(get_async_session),
):
    user_rating, ids = await select_top_category(
        client=client,
        category=category,
        first_index=first_index,
        last_index=last_index,
    )
    result_users_info = await select_user(
        session=session,
        ids=ids,
        first_index=first_index,
        last_index=last_index
    )
    total = await select_total_user_in_category(
        client=client, category=category
    )
    result = mapped_user_info_rating(
        user_rating=user_rating, users_info=result_users_info
    )
    return UsersRating(items=result, total=total)


@router.get("/categories", response_model=TopCategories)
async def select_categories(
    first_index: int = 0,
    last_index: int = 10,
    client: aioredis.Redis = Depends(get_async_redis_session),
):
    items = await select_top_categories(
        client=client,
        first_index=first_index,
        last_index=last_index,
    )
    total = await select_total_categories(client=client)
    return TopCategories(items=items, total=total)
