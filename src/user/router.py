from fastapi import Depends, Response, APIRouter
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_async_session
from passwordutils import create_password
from user.crud import add_new_user
from user.scheme import StatusSuccess, UserCreate

router = APIRouter(prefix="/api/v1/user", tags=["user"])


@router.post("/register", response_model=StatusSuccess)
async def register(
    response: Response,
    user_value: UserCreate,
    session: AsyncSession = Depends(get_async_session),
):
    password = await create_password(user_value.password)
    await add_new_user(
        session=session,
        login=user_value.login,
        password=password,
        email=user_value.email
    )
    return StatusSuccess()
