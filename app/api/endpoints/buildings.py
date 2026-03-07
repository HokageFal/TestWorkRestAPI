from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_db, verify_api_key
from app.core.exceptions import BuildingNotFoundError, ValidationError
from app.schemas.building import BuildingCreate, BuildingResponse
from app.services import building_service

router = APIRouter(prefix="/buildings", tags=["buildings"])


@router.post(
    "/",
    response_model=BuildingResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Создать здание",
)
async def create_building(
    building_data: BuildingCreate,
    db: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    try:
        building = await building_service.create_building(
            db,
            address=building_data.address,
            latitude=building_data.latitude,
            longitude=building_data.longitude,
        )
        return building
    except ValidationError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get(
    "/",
    response_model=list[BuildingResponse],
    summary="Получить список всех зданий",
)
async def get_buildings(
    db: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    buildings = await building_service.get_all_buildings(db)
    return buildings


@router.get(
    "/{building_id}",
    response_model=BuildingResponse,
    summary="Получить здание по ID",
)
async def get_building(
    building_id: int,
    db: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    try:
        building = await building_service.get_building_by_id(db, building_id)
        return building
    except BuildingNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
