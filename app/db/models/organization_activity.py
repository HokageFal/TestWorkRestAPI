from sqlalchemy import ForeignKey, Table, Column

from app.db.models.base import Base


organization_activities = Table(
    "organization_activities",
    Base.metadata,
    Column(
        "organization_id",
        ForeignKey("organizations.id"),
        primary_key=True
    ),
    Column(
        "activity_id",
        ForeignKey("activities.id"),
        primary_key=True
    ),
)