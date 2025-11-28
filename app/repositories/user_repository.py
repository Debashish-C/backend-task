from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from sqlalchemy.exc import IntegrityError
from typing import Optional

from app.models.user_model import UserDB


class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def find_by_email(self, email: str) -> Optional[UserDB]:
        """Get a user by email."""
        query = select(UserDB).where(UserDB.email == email)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()

    async def create_user(self, name: str, email: str, hashed_password: str) -> UserDB:
        """Create a new user."""
        user = UserDB(
            name=name,
            email=email,
            hashed_password=hashed_password,
        )
        self.session.add(user)
        try:
            await self.session.commit()
            await self.session.refresh(user)
            return user
        except IntegrityError:
            await self.session.rollback()
            raise ValueError("User with this email already exists")

    async def get_user_by_id(self, user_id: int) -> Optional[UserDB]:
        """Get a user by ID."""
        query = select(UserDB).where(UserDB.id == user_id)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()

    async def update_user(self, user_id: int, name: Optional[str] = None, email: Optional[str] = None) -> bool:
        """Update user profile."""
        update_data = {}
        if name is not None:
            update_data["name"] = name
        if email is not None:
            update_data["email"] = email

        if not update_data:
            return False

        query = (
            update(UserDB)
            .where(UserDB.id == user_id)
            .values(**update_data)
        )

        try:
            result = await self.session.execute(query)
            await self.session.commit()
            return result.rowcount > 0
        except IntegrityError:
            await self.session.rollback()
            raise ValueError("Email already in use")
        except Exception:
            await self.session.rollback()
            return False
