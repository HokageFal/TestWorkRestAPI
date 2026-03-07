from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_db, verify_api_key
from app.core.exceptions import (
    ActivityNotFoundError,
    BuildingNotFoundError,
    OrganizationNotFoundError,
    ValidationError,
)
from app.schemas.organization import (
    OrganizationCreate,
    OrganizationResponse,
    OrganizationSearchByLocation,
    OrganizationSearchByRectangle,
)
from app.services import organization_service

router = APIRouter(prefix="/organizations", tags=["organizations"])


@router.post(
    "/",
    response_model=OrganizationResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Создать организацию",
)
async def create_organization(
    organization_data: OrganizationCreate,
    db: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    try:
        organization = await organization_service.create_organization(
            db,
            name=organization_data.name,
            building_id=organization_data.building_id,
            phones=organization_data.phones,
            activity_ids=organization_data.activity_ids,
        )
        return organization
    except ValidationError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except (BuildingNotFoundError, ActivityNotFoundError) as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.get(
    "/{organization_id}",
    response_model=OrganizationResponse,
    summary="Получить информацию об организации по ID",
)
async def get_organization(
    organization_id: int,
    db: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    try:
        organization = await organization_service.get_organization_by_id(
            db, organization_id
        )
        return organization
    except OrganizationNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.get(
    "/by-building/{building_id}",
    response_model=list[OrganizationResponse],
    summary="Получить список организаций в конкретном здании",
)
async def get_organizations_by_building(
    building_id: int,
    db: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    try:
        organizations = await organization_service.get_organizations_by_building(
            db, building_id
        )
        return organizations
    except BuildingNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.get(
    "/by-activity/{activity_id}",
    response_model=list[OrganizationResponse],
    summary="Получить список организаций по виду деятельности",
)
async def get_organizations_by_activity(
    activity_id: int,
    db: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    try:
        organizations = await organization_service.get_organizations_by_activity(
            db, activity_id
        )
        return organizations
    except ActivityNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.get(
    "/search/by-activity-tree/{activity_id}",
    response_model=list[OrganizationResponse],
    summary="Поиск организаций по дереву деятельности",
    description="Поиск организаций по виду деятельности включая все вложенные виды деятельности",
)
async def search_organizations_by_activity_tree(
    activity_id: int,
    db: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    try:
        organizations = (
            await organization_service.search_organizations_by_activity_tree(
                db, activity_id
            )
        )
        return organizations
    except ActivityNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.get(
    "/search/by-name",
    response_model=list[OrganizationResponse],
    summary="Поиск организаций по названию",
)
async def search_organizations_by_name(
    name: str = Query(..., min_length=1),
    db: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    try:
        organizations = await organization_service.search_organizations_by_name(
            db, name
        )
        return organizations
    except ValidationError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post(
    "/search/by-radius",
    response_model=list[OrganizationResponse],
    summary="Поиск организаций в радиусе от точки",
)
async def search_organizations_by_radius(
    search_params: OrganizationSearchByLocation,
    db: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    try:
        organizations = await organization_service.get_organizations_in_radius(
            db,
            latitude=search_params.latitude,
            longitude=search_params.longitude,
            radius_km=search_params.radius_km,
        )
        return organizations
    except ValidationError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post(
    "/search/by-rectangle",
    response_model=list[OrganizationResponse],
    summary="Поиск организаций в прямоугольной области",
)
async def search_organizations_by_rectangle(
    search_params: OrganizationSearchByRectangle,
    db: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    try:
        organizations = await organization_service.get_organizations_in_rectangle(
            db,
            min_latitude=search_params.min_latitude,
            max_latitude=search_params.max_latitude,
            min_longitude=search_params.min_longitude,
            max_longitude=search_params.max_longitude,
        )
        return organizations
    except ValidationError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
