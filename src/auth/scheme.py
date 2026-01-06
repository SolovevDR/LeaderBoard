from pydantic import BaseModel


class AccessTokens(BaseModel):
    access_token: str


class Auth(BaseModel):
    login_email: str
    password: str
