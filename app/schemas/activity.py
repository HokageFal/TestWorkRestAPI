from pydantic import BaseModel, Field


class ActivityBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)


class ActivityCreate(ActivityBase):
    parent_id: int | None = None


class ActivityResponse(ActivityBase):
    id: int
    parent_id: int | None

    class Config:
        from_attributes = True
