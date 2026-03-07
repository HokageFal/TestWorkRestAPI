from pydantic import BaseModel, Field

from app.schemas.activity import ActivityResponse
from app.schemas.building import BuildingResponse


class OrganizationPhoneResponse(BaseModel):
    id: int
    phone: str

    class Config:
        from_attributes = True


class OrganizationBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)


class OrganizationCreate(OrganizationBase):
    building_id: int
    phones: list[str] = Field(default_factory=list)
    activity_ids: list[int] = Field(default_factory=list)


class OrganizationResponse(OrganizationBase):
    id: int
    building_id: int
    building: BuildingResponse
    phones: list[OrganizationPhoneResponse]
    activities: list[ActivityResponse]

    class Config:
        from_attributes = True


class OrganizationSearchByLocation(BaseModel):
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)
    radius_km: float = Field(..., gt=0)


class OrganizationSearchByRectangle(BaseModel):
    min_latitude: float = Field(..., ge=-90, le=90)
    max_latitude: float = Field(..., ge=-90, le=90)
    min_longitude: float = Field(..., ge=-180, le=180)
    max_longitude: float = Field(..., ge=-180, le=180)
