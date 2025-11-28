from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.schemas.user_schema import UserResponse, UserUpdate
from app.core.security import get_current_user
from app.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["Users"])


# Get Current User Profile
@router.get("/me", response_model=UserResponse)
async def get_profile(
    current_user=Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    user_service = UserService(db)
    user = await user_service.get_user_by_id(int(current_user["user_id"]))
    return user


# Update Profile
@router.put("/me", response_model=UserResponse)
async def update_profile(
    payload: UserUpdate,
    current_user=Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    user_service = UserService(db)
    updated = await user_service.update_user(int(current_user["user_id"]), payload)
    return updated
