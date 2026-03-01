import uuid
from datetime import datetime, timezone
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from redis.asyncio import Redis

from app.core.security import (
    verify_password,
    create_access_token,
    create_refresh_token,
    decode_token,
)
from app.core.constants import REFRESH_TOKEN_TYPE, ACCESS_TOKEN_TYPE
from app.services.user_service import UserService
from app.core.config import get_settings

settings = get_settings()


class AuthService:
    def __init__(self, db: AsyncSession, redis: Redis):
        self.db = db
        self.redis = redis
        self.user_service = UserService(db)

    async def register(self, email: str, username: str, password: str, role: str | None = None):
        existing = await self.user_service.get_by_email(email)
        if existing:
            raise HTTPException(status_code=400, detail="Email already registered")

        # IMPORTANT: preserve provided role
        user_role = role if role in ["admin", "user"] else "user"

        return await self.user_service.create_user(
            email=email,
            username=username,
            password=password,
            role=user_role,
        )
    
    async def login(self, email: str, password: str):
        user = await self.user_service.get_by_email(email)
        if not user or not verify_password(password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials",
            )

        subject = str(user.id)
        access_token = create_access_token(subject)
        refresh_token = create_refresh_token(subject)

        await self.redis.set(
            f"refresh:{refresh_token}",
            subject,
            ex=settings.REFRESH_TOKEN_EXPIRE_DAYS * 86400,
        )

        return access_token, refresh_token

    async def refresh(self, refresh_token: str):
        try:
            payload = decode_token(refresh_token)
        except Exception:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token",
            )

        if payload.get("type") != REFRESH_TOKEN_TYPE:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token type",
            )

        stored = await self.redis.get(f"refresh:{refresh_token}")
        if not stored:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token revoked or expired",
            )

        user_id = payload.get("sub")
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token payload",
            )

        access_token = create_access_token(user_id)
        new_refresh = create_refresh_token(user_id)

        # rotate refresh token
        await self.redis.delete(f"refresh:{refresh_token}")
        await self.redis.set(
            f"refresh:{new_refresh}",
            user_id,
            ex=settings.REFRESH_TOKEN_EXPIRE_DAYS * 86400,
        )

        return access_token, new_refresh

    async def logout(self, refresh_token: str):
        await self.redis.delete(f"refresh:{refresh_token}")