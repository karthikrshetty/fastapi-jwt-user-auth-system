from fastapi import APIRouter, Depends
from app.schemas.auth import (
    RegisterRequest,
    LoginRequest,
    TokenResponse,
    RefreshRequest,
)
from app.schemas.user import UserRead
from app.api.deps import get_auth_service, get_current_user

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register")
async def register(
    data: RegisterRequest,
    service=Depends(get_auth_service),
):
    user = await service.register(
        email=data.email,
        username=data.username,
        password=data.password,
        role=data.role,  # <-- THIS WAS MISSING
    )

    return {
        "id": user.id,
        "email": user.email,
        "username": user.username,
        "role": user.role,
    }

@router.post("/login", response_model=TokenResponse)
async def login(
    data: LoginRequest,
    auth_service=Depends(get_auth_service),
):
    access, refresh = await auth_service.login(
        data.email,
        data.password,
    )
    return TokenResponse(
        access_token=access,
        refresh_token=refresh,
    )


@router.post("/refresh", response_model=TokenResponse)
async def refresh(
    data: RefreshRequest,
    auth_service=Depends(get_auth_service),
):
    access, refresh_token = await auth_service.refresh(
        data.refresh_token
    )
    return TokenResponse(
        access_token=access,
        refresh_token=refresh_token,
    )


@router.post("/logout")
async def logout(
    data: RefreshRequest,
    auth_service=Depends(get_auth_service),
):
    await auth_service.logout(data.refresh_token)
    return {"detail": "Logged out"}


@router.get("/me", response_model=UserRead)
async def me(user=Depends(get_current_user)):
    return user