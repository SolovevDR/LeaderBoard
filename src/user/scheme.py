import re
from datetime import datetime

from pydantic import BaseModel, field_validator

from enums import ExceptionMessage
from exceptions.exceptions import ValidationError


class UserCreate(BaseModel):
    login: str
    password: str
    email: str

    @field_validator("login")
    def validate_login(cls, login: str) -> str:
        if login == "":
            raise ValidationError(
                message=ExceptionMessage.NullValueMessage.value,
                path="login",
            )
        return login

    @field_validator("password")
    def validate_password(cls, password: str) -> str:
        pattern = (
            r"^(?=.[a-z])(?=.[A-Z])(?=.\d)(?=.[!@#$%^&()_+{}\[\]:;<>,.?~\\/-]).{8,}$"
        )
        if bool(re.match(pattern, password)):
            raise ValidationError(
                message=ExceptionMessage.PasswordValueMessage.value,
                path="password",
            )
        return password

    @field_validator("email")
    def validate_email(cls, email: str) -> str:
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        if not re.match(pattern, email):
            raise ValidationError(
                message=ExceptionMessage.EmailValueMessage.value,
                path="email",
            )
        return email


class StatusSuccess(BaseModel):
    pass


class UserInfo(BaseModel):
    email: str
    login: str
    last_loging: datetime | None
    role_name: str | None

    class Config:
        from_attributes = True
