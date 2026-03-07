from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_db, verify_api_key
from app.core.exceptions import (
    ActivityNotFoundError,
    MaxActivityLevelError,
    ValidationError,
)
from app.schemas.activity import ActivityCreate, ActivityResponse
from app.services import activity_service

router = APIRouter(prefix="/activities", tags=["activities"])


@router.post(
    "/",
    response_model=ActivityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Создать деятельность",
)
async def create_activity(
    activity_data: ActivityCreate,
    db: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    try:
        activity = await activity_service.create_activity(
            db,
            name=activity_data.name,
            parent_id=activity_data.parent_id,
        )
        return activity
    except (ValidationError, MaxActivityLevelError) as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except ActivityNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.get(
    "/{activity_id}",
    response_model=ActivityResponse,
    summary="Получить деятельность по ID",
)
async def get_activity(
    activity_id: int,
    db: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    try:
        activity = await activity_service.get_activity_by_id(db, activity_id)
        return activity
    except ActivityNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
