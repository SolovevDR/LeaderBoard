import bcrypt

from exceptions.exceptions import LoginError


async def create_password(password: str = None) -> str | None:
    if password:
        return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


async def check_password(value_password: str, user_password: str) -> None:
    if not bcrypt.checkpw(value_password.encode("utf-8"), user_password.encode("utf-8")):
        raise LoginError
