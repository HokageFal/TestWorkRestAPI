from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.organization_phone import OrganizationPhone


async def create_organization_phone(
    db: AsyncSession, organization_id: int, phone: str
) -> OrganizationPhone:
    organization_phone = OrganizationPhone(
        organization_id=organization_id, phone=phone
    )
    db.add(organization_phone)
    await db.flush()
    return organization_phone
