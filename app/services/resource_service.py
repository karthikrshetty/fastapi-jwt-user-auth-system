from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.models.resource import Resource


class ResourceService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_resources_for_role(self, role: str):
        if role == "admin":
            result = await self.db.execute(select(Resource))
        else:
            result = await self.db.execute(
                select(Resource).where(Resource.required_role == "user")
            )

        return result.scalars().all()