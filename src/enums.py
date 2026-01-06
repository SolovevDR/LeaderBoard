from enum import Enum, IntEnum


class TokensName(Enum):
    ACCESS_TOKEN = "access_token"
    REFRESH_TOKEN = "refresh_token"


class Role(IntEnum):
    USER = 1
    ADMIN = 2

class ExceptionMessage(Enum):
    NullValueMessage = "null value"
    NotUniqueValueMessage = "not unique value"
    PasswordValueMessage = (
        "the password must be at least 8 characters long and contain a combination "
        "of uppercase and lowercase letters and numbers and special characters"
    )
    EmailValueMessage = "not email value"
