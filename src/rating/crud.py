from sqlalchemy import select, case
from sqlalchemy.ext.asyncio import AsyncSession

from models import User
from rating.scheme import UserInfo


async def select_user(
    session: AsyncSession, ids: list[int], first_index: int, last_index: int
) -> list[UserInfo]:
    ordering = case(
        {id_: index for index, id_ in enumerate(ids)}, value=User.id
    )
    query = (
        select(User.id, User.login, User.email)
        .where(User.id.in_(ids))
        .order_by(ordering)
        .offset(first_index)
        .limit(last_index - first_index)
    )
    result = await session.execute(query)
    result = [UserInfo.model_validate(user) for user in result]
    return result

