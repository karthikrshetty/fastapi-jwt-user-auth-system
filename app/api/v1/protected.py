from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user, require_role
from app.db.session import get_db
from app.services.resource_service import ResourceService

router = APIRouter(prefix="/data", tags=["protected"])


@router.get("/dashboard")
async def dashboard(
    user=Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = ResourceService(db)
    resources = await service.get_resources_for_role(user.role)

    return {
        "user": user.username,
        "role": user.role,
        "resources": [
            {
                "name": r.name,
                "content": r.content,
                "required_role": r.required_role,
            }
            for r in resources
        ],
    }


@router.get("/admin")
async def admin_data(
    user=Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    service = ResourceService(db)
    resources = await service.get_resources_for_role("admin")

    return {
        "admin": user.username,
        "resources": [
            {
                "name": r.name,
                "content": r.content,
                "required_role": r.required_role,
            }
            for r in resources
        ],
    }