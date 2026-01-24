from uuid import UUID
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from src.modules.common.repository import Repository
from src.modules.users.models.user import User


class UserRepository(Repository):

    def __init__(self, session: AsyncSession):
        super().__init__(session)

    async def get_all(self):
        stmt = select(User)
        result = await self.db.scalars(stmt)

        return result.all()

    async def get_by(self, user_id: UUID) -> User | None:
        stmt = select(User).where(User.id == user_id).options(selectinload(User.teams))

        return await self.db.scalar(stmt)

    async def get_by_email(self, email: str) -> User | None:
        stmt = select(User).where(User.email == email)

        return await self.db.scalar(stmt)

    async def get_by_username(self, username: str) -> User | None:
        stmt = select(User).where(User.username == username)

        return await self.db.scalar(stmt)

    async def create(self, user: User) -> None:
        self.db.add(user)

    async def delete(self, user: User) -> None:
        await self.db.delete(user)
