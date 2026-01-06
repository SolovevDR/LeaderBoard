from typing import Optional

from pydantic import BaseModel


class CategoryInfo(BaseModel):
    category: str
    score: int


class TopCategories(BaseModel):
    items: list[CategoryInfo]
    total: int


class UserInfo(BaseModel):
    id: Optional[int]
    login: Optional[str] = None
    email: Optional[str] = None
    score: Optional[int] = None

    class Config:
        from_attributes = True


class UsersRating(BaseModel):
    items: list[UserInfo]
    total: int