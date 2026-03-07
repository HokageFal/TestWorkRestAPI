from sqlalchemy.ext.asyncio import AsyncSession

from app.core.constants import MAX_ACTIVITY_NESTING_LEVEL
from app.core.exceptions import (
    ActivityNotFoundError,
    MaxActivityLevelError,
    ValidationError,
)
from app.db.cruds import activity as activity_crud
from app.db.models.activity import Activity


def _validate_name(name: str) -> None:
    if not name or not name.strip():
        raise ValidationError("Название деятельности не может быть пустым")


async def _get_activity_level(db: AsyncSession, activity_id: int) -> int:
    level = 0
    current_id = activity_id

    while current_id is not None and level < MAX_ACTIVITY_NESTING_LEVEL + 1:
        activity = await activity_crud.get_activity_by_id(db, current_id)
        if not activity or activity.parent_id is None:
            break
        current_id = activity.parent_id
        level += 1

    return level


async def create_activity(
    db: AsyncSession, name: str, parent_id: int | None = None
) -> Activity:
    _validate_name(name)

    if parent_id is not None:
        parent = await activity_crud.get_activity_by_id(db, parent_id)
        if not parent:
            raise ActivityNotFoundError(
                f"Родительская деятельность с id {parent_id} не найдена"
            )

        parent_level = await _get_activity_level(db, parent_id)
        if parent_level >= MAX_ACTIVITY_NESTING_LEVEL - 1:
            raise MaxActivityLevelError(
                f"Максимальный уровень вложенности деятельности - {MAX_ACTIVITY_NESTING_LEVEL}"
            )

    activity = await activity_crud.create_activity(db, name, parent_id)
    await db.commit()
    return await activity_crud.get_activity_by_id(db, activity.id)


async def get_activity_by_id(db: AsyncSession, activity_id: int) -> Activity:
    activity = await activity_crud.get_activity_by_id(db, activity_id)
    if not activity:
        raise ActivityNotFoundError(f"Деятельность с id {activity_id} не найдена")
    return activity


async def get_activity_tree_ids(db: AsyncSession, activity_id: int) -> list[int]:
    all_activity_ids = [activity_id]

    level1_children = await activity_crud.get_children_activities(db, activity_id)
    level1_ids = [child.id for child in level1_children]
    all_activity_ids.extend(level1_ids)

    for level1_id in level1_ids:
        level2_children = await activity_crud.get_children_activities(db, level1_id)
        level2_ids = [child.id for child in level2_children]
        all_activity_ids.extend(level2_ids)

    return all_activity_ids
