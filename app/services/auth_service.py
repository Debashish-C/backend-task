from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from app.repositories.user_repository import UserRepository
from app.schemas.user_schema import UserCreate, UserLogin, UserResponse
from app.core.security import hash_password, verify_password
from app.core.jwt import create_access_token


class AuthService:
    def __init__(self, session: AsyncSession):
        self.user_repo = UserRepository(session)

    # Register New User
    async def register(self, data: UserCreate) -> UserResponse:
        # Check duplicate email
        existing_user = await self.user_repo.find_by_email(data.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )

        try:
            user = await self.user_repo.create_user(
                name=data.name,
                email=data.email,
                hashed_password=hash_password(data.password),
            )

            return UserResponse(
                _id=str(user.id),
                name=user.name,
                email=user.email
            )
        except ValueError as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(e)
            )

    # Login User
    async def login(self, data: UserLogin) -> str:
        user = await self.user_repo.find_by_email(data.email)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )

        if not verify_password(data.password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )

        token = create_access_token({
            "user_id": str(user.id),
            "email": user.email,
        })

        return token
