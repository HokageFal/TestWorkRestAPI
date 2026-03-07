from sqlalchemy import delete, insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.organization_activity import organization_activities


async def add_activity_to_organization(
    db: AsyncSession, organization_id: int, activity_id: int
) -> None:
    stmt = insert(organization_activities).values(
        organization_id=organization_id, activity_id=activity_id
    )
    await db.execute(stmt)
    await db.flush()


async def remove_activity_from_organization(
    db: AsyncSession, organization_id: int, activity_id: int
) -> None:
    stmt = delete(organization_activities).where(
        organization_activities.c.organization_id == organization_id,
        organization_activities.c.activity_id == activity_id,
    )
    await db.execute(stmt)
    await db.flush()
