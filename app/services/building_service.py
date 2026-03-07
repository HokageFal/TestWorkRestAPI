from sqlalchemy.ext.asyncio import AsyncSession

from app.core.constants import MAX_LATITUDE, MAX_LONGITUDE, MIN_LATITUDE, MIN_LONGITUDE
from app.core.exceptions import BuildingNotFoundError, ValidationError
from app.db.cruds import building as building_crud
from app.db.models.building import Building


def _validate_address(address: str) -> None:
    if not address or not address.strip():
        raise ValidationError("Адрес не может быть пустым")


def _validate_coordinates(latitude: float, longitude: float) -> None:
    if not (MIN_LATITUDE <= latitude <= MAX_LATITUDE):
        raise ValidationError(
            f"Широта должна быть в диапазоне от {MIN_LATITUDE} до {MAX_LATITUDE}"
        )

    if not (MIN_LONGITUDE <= longitude <= MAX_LONGITUDE):
        raise ValidationError(
            f"Долгота должна быть в диапазоне от {MIN_LONGITUDE} до {MAX_LONGITUDE}"
        )


async def create_building(
    db: AsyncSession, address: str, latitude: float, longitude: float
) -> Building:
    _validate_address(address)
    _validate_coordinates(latitude, longitude)

    building = await building_crud.create_building(db, address, latitude, longitude)
    await db.commit()
    return await building_crud.get_building_by_id(db, building.id)


async def get_all_buildings(db: AsyncSession) -> list[Building]:
    return await building_crud.get_all_buildings(db)


async def get_building_by_id(db: AsyncSession, building_id: int) -> Building:
    building = await building_crud.get_building_by_id(db, building_id)
    if not building:
        raise BuildingNotFoundError(f"Здание с id {building_id} не найдено")
    return building
