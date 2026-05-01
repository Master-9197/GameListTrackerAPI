from sqlalchemy.ext.asyncio import create_async_engine
from src.config import settings
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.ext.asyncio import async_sessionmaker


engine = create_async_engine(settings.db_url.unicode_string())
sessionmaker = async_sessionmaker(bind=engine, autoflush=False)


class Base(DeclarativeBase):
    pass


async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def delete_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


async def get_db_session():
    async with sessionmaker.begin() as session:
        try:
            yield session
        finally:
            await session.close()
