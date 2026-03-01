from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.api.v1.auth import router as auth_router
from app.api.v1.protected import router as protected_router
from app.db.base import Base
from app.db.session import engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    # Shutdown (optional future cleanup)


app = FastAPI(
    title="FastAPI JWT RBAC System",
    lifespan=lifespan,
)

app.include_router(auth_router)
app.include_router(protected_router)


@app.get("/health")
async def health_check():
    return {"status": "ok"}