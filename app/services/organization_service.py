from sqlalchemy.ext.asyncio import AsyncSession

from app.core.constants import (
    MAX_LATITUDE,
    MAX_LONGITUDE,
    MIN_LATITUDE,
    MIN_LONGITUDE,
)
from app.core.exceptions import OrganizationNotFoundError, ValidationError
from app.db.cruds import building as building_crud
from app.db.cruds import organization as organization_crud
from app.db.cruds import organization_activity as org_activity_crud
from app.db.cruds import organization_phone as phone_crud
from app.db.models.organization import Organization
from app.services import activity_service, building_service


def _validate_coordinates(latitude: float, longitude: float) -> None:
    if not (MIN_LATITUDE <= latitude <= MAX_LATITUDE):
        raise ValidationError(
            f"Широта должна быть в диапазоне от {MIN_LATITUDE} до {MAX_LATITUDE}"
        )

    if not (MIN_LONGITUDE <= longitude <= MAX_LONGITUDE):
        raise ValidationError(
            f"Долгота должна быть в диапазоне от {MIN_LONGITUDE} до {MAX_LONGITUDE}"
        )


def _validate_name(name: str) -> None:
    if not name or not name.strip():
        raise ValidationError("Название не может быть пустым")


async def create_organization(
    db: AsyncSession,
    name: str,
    building_id: int,
    phones: list[str] | None = None,
    activity_ids: list[int] | None = None,
) -> Organization:
    _validate_name(name)
    await building_service.get_building_by_id(db, building_id)

    organization = await organization_crud.create_organization(db, name, building_id)

    if phones:
        for phone in phones:
            if phone and phone.strip():
                await phone_crud.create_organization_phone(db, organization.id, phone)

    if activity_ids:
        for activity_id in activity_ids:
            await activity_service.get_activity_by_id(db, activity_id)
            await org_activity_crud.add_activity_to_organization(
                db, organization.id, activity_id
            )

    await db.commit()

    return await organization_crud.get_organization_by_id(db, organization.id)


async def get_organization_by_id(
    db: AsyncSession, organization_id: int
) -> Organization:
    organization = await organization_crud.get_organization_by_id(db, organization_id)
    if not organization:
        raise OrganizationNotFoundError(
            f"Организация с id {organization_id} не найдена"
        )
    return organization


async def get_organizations_by_building(
    db: AsyncSession, building_id: int
) -> list[Organization]:
    await building_service.get_building_by_id(db, building_id)
    return await organization_crud.get_organizations_by_building(db, building_id)


async def get_organizations_by_activity(
    db: AsyncSession, activity_id: int
) -> list[Organization]:
    await activity_service.get_activity_by_id(db, activity_id)
    return await organization_crud.get_organizations_by_activity(db, activity_id)


async def search_organizations_by_activity_tree(
    db: AsyncSession, activity_id: int
) -> list[Organization]:
    await activity_service.get_activity_by_id(db, activity_id)
    activity_ids = await activity_service.get_activity_tree_ids(db, activity_id)
    return await organization_crud.get_organizations_by_activity_ids(db, activity_ids)


async def search_organizations_by_name(
    db: AsyncSession, name: str
) -> list[Organization]:
    _validate_name(name)
    return await organization_crud.search_organizations_by_name(db, name)


async def get_organizations_in_radius(
    db: AsyncSession, latitude: float, longitude: float, radius_km: float
) -> list[Organization]:
    _validate_coordinates(latitude, longitude)
    if radius_km <= 0:
        raise ValidationError("Радиус должен быть положительным числом")

    building_ids = await building_crud.get_buildings_in_radius(
        db, latitude, longitude, radius_km
    )

    return (
        await organization_crud.get_organizations_by_building_ids(db, building_ids)
        if building_ids
        else []
    )


async def get_organizations_in_rectangle(
    db: AsyncSession,
    min_latitude: float,
    max_latitude: float,
    min_longitude: float,
    max_longitude: float,
) -> list[Organization]:
    _validate_coordinates(min_latitude, min_longitude)
    _validate_coordinates(max_latitude, max_longitude)

    if min_latitude >= max_latitude:
        raise ValidationError("Минимальная широта должна быть меньше максимальной")
    if min_longitude >= max_longitude:
        raise ValidationError("Минимальная долгота должна быть меньше максимальной")

    building_ids = await building_crud.get_buildings_in_rectangle(
        db, min_latitude, max_latitude, min_longitude, max_longitude
    )

    return (
        await organization_crud.get_organizations_by_building_ids(db, building_ids)
        if building_ids
        else []
    )
