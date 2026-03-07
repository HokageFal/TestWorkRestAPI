from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.db.models.activity import Activity
from app.db.models.organization import Organization


async def create_organization(
    db: AsyncSession, name: str, building_id: int
) -> Organization:
    organization = Organization(name=name, building_id=building_id)
    db.add(organization)
    await db.flush()
    return organization


async def get_organization_by_id(
    db: AsyncSession, organization_id: int
) -> Organization | None:
    stmt = (
        select(Organization)
        .options(
            selectinload(Organization.building),
            selectinload(Organization.phones),
            selectinload(Organization.activities),
        )
        .where(Organization.id == organization_id)
    )
    result = await db.execute(stmt)
    return result.scalar_one_or_none()


async def get_organizations_by_building(
    db: AsyncSession, building_id: int
) -> list[Organization]:
    stmt = (
        select(Organization)
        .options(
            selectinload(Organization.building),
            selectinload(Organization.phones),
            selectinload(Organization.activities),
        )
        .where(Organization.building_id == building_id)
    )
    result = await db.execute(stmt)
    return result.scalars().all()


async def get_organizations_by_activity(
    db: AsyncSession, activity_id: int
) -> list[Organization]:
    stmt = (
        select(Organization)
        .join(Organization.activities)
        .options(
            selectinload(Organization.building),
            selectinload(Organization.phones),
            selectinload(Organization.activities),
        )
        .where(Activity.id == activity_id)
    )
    result = await db.execute(stmt)
    return result.unique().scalars().all()


async def get_organizations_by_activity_ids(
    db: AsyncSession, activity_ids: list[int]
) -> list[Organization]:
    stmt = (
        select(Organization)
        .join(Organization.activities)
        .options(
            selectinload(Organization.building),
            selectinload(Organization.phones),
            selectinload(Organization.activities),
        )
        .where(Activity.id.in_(activity_ids))
        .distinct()
    )
    result = await db.execute(stmt)
    return result.unique().scalars().all()


async def search_organizations_by_name(
    db: AsyncSession, name: str
) -> list[Organization]:
    stmt = (
        select(Organization)
        .options(
            selectinload(Organization.building),
            selectinload(Organization.phones),
            selectinload(Organization.activities),
        )
        .where(Organization.name.ilike(f"%{name}%"))
    )
    result = await db.execute(stmt)
    return result.scalars().all()


async def get_organizations_by_building_ids(
    db: AsyncSession, building_ids: list[int]
) -> list[Organization]:
    stmt = (
        select(Organization)
        .options(
            selectinload(Organization.building),
            selectinload(Organization.phones),
            selectinload(Organization.activities),
        )
        .where(Organization.building_id.in_(building_ids))
    )
    result = await db.execute(stmt)
    return result.scalars().all()



