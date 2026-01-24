from unittest.mock import AsyncMock
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
import pytest

from src.modules.users.models.user import User
from src.modules.users.models.user_repository import UserRepository
from src.modules.users.services.users_service import UsersService
from src.modules.users.controllers.dtos.user_dto import CreateUserBody


@pytest.fixture
def fake_db_session():
    return AsyncMock(spec=AsyncSession)


@pytest.fixture
def user_repository():
    return AsyncMock(spec=UserRepository)


@pytest.fixture
def users_service(fake_db_session, user_repository):
    return UsersService(db=fake_db_session, user_repository=user_repository)


class TestCreateUser:
    @pytest.mark.asyncio
    async def test_create_user_with_same_email_already_taken(
        self,
        users_service,
    ):
        users_service.user_repository.get_by_email.return_value = User()

        with pytest.raises(HTTPException) as exp:
            await users_service.create_user(
                new_user=CreateUserBody(
                    email="uriferg@gmail.com",
                    username="uriel",
                    role="USER",
                    password="holaHolita",
                )
            )

        assert exp.value.status_code == 409
        assert exp.value.detail == "User with email uriferg@gmail.com already exists"
        user_repository.get_by_email.assert_awaited_once()

    @pytest.mark.asyncio
    async def test_create_user(self, users_service):
        users_service.user_repository.get_by_email.return_value = None

        result = await users_service.create_user(
            new_user=CreateUserBody(
                email="uriferg@gmail.com",
                username="uriel",
                role="USER",
                password="holaHolita",
            )
        )

        assert result
