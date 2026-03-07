from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import func

from app.db.models.building import Building


async def create_building(
    db: AsyncSession, address: str, latitude: float, longitude: float
) -> Building:
    building = Building(address=address, latitude=latitude, longitude=longitude)
    db.add(building)
    await db.flush()
    return building


async def get_all_buildings(db: AsyncSession) -> list[Building]:
    stmt = select(Building)
    result = await db.execute(stmt)
    return result.scalars().all()


async def get_building_by_id(db: AsyncSession, building_id: int) -> Building | None:
    stmt = select(Building).where(Building.id == building_id)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()


async def get_buildings_in_radius(
    db: AsyncSession, latitude: float, longitude: float, radius_km: float
) -> list[int]:
    lat_rad = func.radians(latitude)
    lon_rad = func.radians(longitude)
    building_lat_rad = func.radians(Building.latitude)
    building_lon_rad = func.radians(Building.longitude)

    cos_distance = (
        func.sin(lat_rad) * func.sin(building_lat_rad)
        + func.cos(lat_rad)
        * func.cos(building_lat_rad)
        * func.cos(building_lon_rad - lon_rad)
    )

    cos_distance_clamped = func.least(func.greatest(cos_distance, -1.0), 1.0)

    distance = func.acos(cos_distance_clamped) * 6371.0

    stmt = select(Building.id).where(distance <= radius_km)
    result = await db.execute(stmt)
    return result.scalars().all()


async def get_buildings_in_rectangle(
    db: AsyncSession,
    min_latitude: float,
    max_latitude: float,
    min_longitude: float,
    max_longitude: float,
) -> list[int]:
    stmt = select(Building.id).where(
        Building.latitude >= min_latitude,
        Building.latitude <= max_latitude,
        Building.longitude >= min_longitude,
        Building.longitude <= max_longitude,
    )
    result = await db.execute(stmt)
    return result.scalars().all()
