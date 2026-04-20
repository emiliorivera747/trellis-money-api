from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.auth import get_current_user
from app.core.database import get_db
from app.models.user import User
from app.schemas.user import UserResponse

router = APIRouter(prefix="/api/users", tags=["users"])


@router.get("/id", response_model=UserResponse)
async def get_current_user_by_id(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    Returns the authenticated user's record from the database.

    Mirrors GET /api/users/id in the Next.js app.
    Requires: Authorization: Bearer <supabase_access_token>
    """
    result = await db.execute(
        select(User).where(User.user_id == current_user["id"]).limit(1)
    )
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(status_code=404, detail="User does not exist")

    return user
