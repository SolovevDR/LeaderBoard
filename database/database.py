from sqlalchemy import MetaData
from sqlalchemy.ext.declarative import declarative_base

from config import Settings

DATABASE_URL = (
    f"postgresql+asyncpg://{Settings.db_user}:{Settings.db_pass}@"
    f"{Settings.db_host}:{Settings.db_port}/{Settings.db_name}"
)
Base = declarative_base()
metadata = MetaData()
