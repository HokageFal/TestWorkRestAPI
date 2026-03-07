from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.activity import Activity


async def create_activity(
    db: AsyncSession, name: str, parent_id: int | None = None
) -> Activity:
    activity = Activity(name=name, parent_id=parent_id)
    db.add(activity)
    await db.flush()
    return activity


async def get_activity_by_id(db: AsyncSession, activity_id: int) -> Activity | None:
    stmt = select(Activity).where(Activity.id == activity_id)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()


async def get_children_activities(db: AsyncSession, parent_id: int) -> list[Activity]:
    stmt = select(Activity).where(Activity.parent_id == parent_id)
    result = await db.execute(stmt)
    return result.scalars().all()
