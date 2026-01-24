from uuid import UUID
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from src.modules.auth.services.auth_service import AuthService
from src.modules.users.controllers.dtos.user_dto import CreateUserBody, UpdateUserBody
from src.modules.users.models.user import User
from src.modules.users.models.user_repository import UserRepository


class UsersService:

    def __init__(
        self,
        db: AsyncSession,
        user_repository: UserRepository,
    ):
        self.db = db
        self.user_repository = user_repository

    async def get_all_users(self):
        return await self.user_repository.get_all()

    async def get_user_by(self, user_id: UUID):
        user = await self.user_repository.get_by(user_id)

        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        return user

    async def create_user(self, new_user: CreateUserBody):
        user_with_same_email_already_exists = await self.user_repository.get_by_email(
            new_user.email
        )

        if user_with_same_email_already_exists:
            raise HTTPException(
                status_code=409,
                detail=f"User with email {new_user.email} already exists",
            )

        data = new_user.model_dump(exclude={"password"})
        user = User(**data, password=AuthService.hash_password(new_user.password))

        await self.user_repository.create(user)

        await self.db.commit()
        await self.db.refresh(user)

        return user

    async def update_user(self, user_id: UUID, new_update: UpdateUserBody):
        user = await self.get_user_by(user_id)

        for key, value in new_update.model_dump(exclude_unset=True).items():
            setattr(user, key, value)

        await self.db.commit()
        await self.db.refresh(user)

        return user

    async def delete_user(self, user_id: UUID) -> None:
        user = await self.get_user_by(user_id)

        await self.user_repository.delete(user)
