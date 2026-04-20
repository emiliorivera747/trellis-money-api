from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.routers import accounts, users

app = FastAPI(
    title="Trellis Money API",
    description="FastAPI backend for Trellis Money — running alongside Next.js during migration",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router)
app.include_router(accounts.router)


@app.get("/health", tags=["health"])
async def health_check():
    return {"status": "ok"}
