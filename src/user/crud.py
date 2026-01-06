from asyncpg import NotNullViolationError, UniqueViolationError
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from enums import ExceptionMessage
from exceptions.exceptions import ValidationError
from models import User


async def add_new_user(
    session: AsyncSession, login: str, password: str, email: str
) -> None:
    try:
        user = User(login=login, password=password, email=email)
        session.add(user)
        await session.commit()
    except IntegrityError as ex:
        _cause = ex.orig.__cause__
        if isinstance(_cause, NotNullViolationError):
            raise ValidationError(
                message=ExceptionMessage.NullValueMessage.value,
                path=_cause.column_name
            )
        elif isinstance(_cause, UniqueViolationError):
            raise ValidationError(
                message=ExceptionMessage.NotUniqueValueMessage.value,
                path="email_login",
            )
