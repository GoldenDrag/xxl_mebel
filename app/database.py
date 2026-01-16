from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from app.config import database_settings

url = database_settings.url
engine = create_async_engine(url)

session_maker = async_sessionmaker(engine, expire_on_commit=False)