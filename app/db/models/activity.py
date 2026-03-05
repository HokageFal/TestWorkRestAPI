from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.models.base import Base


class Activity(Base):
    __tablename__ = "activities"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)

    parent_id: Mapped[int | None] = mapped_column(
        ForeignKey("activities.id"),
        nullable=True
    )

    parent = relationship(
        "Activity",
        remote_side="Activity.id",
        back_populates="children"
    )

    children = relationship(
        "Activity",
        back_populates="parent",
        cascade="all, delete"
    )

    organizations = relationship(
        "Organization",
        secondary="organization_activities",
        back_populates="activities"
    )
