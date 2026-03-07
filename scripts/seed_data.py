import asyncio
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import AsyncSessionLocal
from app.services import activity_service, building_service, organization_service


async def seed_data():
    async with AsyncSessionLocal() as db:
        print("Создаем здания...")
        building1 = await building_service.create_building(
            db, "г. Москва, ул. Ленина 1", 55.751244, 37.618423
        )
        building2 = await building_service.create_building(
            db, "г. Новосибирск, ул. Блюхера 32/1", 55.030204, 82.920430
        )
        building3 = await building_service.create_building(
            db, "г. Санкт-Петербург, Невский проспект 28", 59.934280, 30.335099
        )
        print(f"Создано зданий: 3")

        print("\nСоздаем деятельности...")
        food = await activity_service.create_activity(db, "Еда", None)
        meat = await activity_service.create_activity(db, "Мясная продукция", food.id)
        dairy = await activity_service.create_activity(
            db, "Молочная продукция", food.id
        )

        auto = await activity_service.create_activity(db, "Автомобили", None)
        trucks = await activity_service.create_activity(db, "Грузовые", auto.id)
        cars = await activity_service.create_activity(db, "Легковые", auto.id)
        print(f"Создано деятельностей: 6")

        print("\nСоздаем организации...")
        org1 = await organization_service.create_organization(
            db,
            "ООО Рога и Копыта",
            building1.id,
            ["8-923-666-13-13", "2-222-222"],
            [meat.id, dairy.id],
        )

        org2 = await organization_service.create_organization(
            db,
            "ИП Васильев",
            building2.id,
            ["3-333-333"],
            [meat.id],
        )

        org3 = await organization_service.create_organization(
            db,
            "АО Автопром",
            building3.id,
            ["8-800-555-35-35"],
            [trucks.id, cars.id],
        )
        print(f"Создано организаций: 3")

        print("\n✓ Тестовые данные успешно загружены!")


if __name__ == "__main__":
    asyncio.run(seed_data())
