from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
import os

def get_database_url():
    return os.getenv("DATABASE_URL")

DATABASE_URL = get_database_url()

engine = create_async_engine(
    DATABASE_URL,
    echo=True,
    future=True
)

async_session_maker = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)


async def get_db() -> AsyncSession:
    async with async_session_maker() as session:
        yield session
