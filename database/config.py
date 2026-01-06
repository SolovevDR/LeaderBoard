from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    db_host: str = Field("postgres.leaderboard", env="DB_HOST")
    db_port: str = Field(..., env="DB_PORT")
    db_name: str = Field(..., env="DB_NAME")
    db_user: str = Field(..., env="DB_USER")
    db_pass: str = Field(..., env="DB_PASS")

    login: str = Field(..., env="ADMIN_LOGIN")
    password: str = Field(..., env="ADMIN_PASSWORD")
    email: str = Field(..., env="ADMIN_EMAIL")
    role: int = Field(..., env="ROLE")

    class Config:
        env_file = ".env.migration"
        env_file_encoding = "utf-8"


Settings = Settings()
