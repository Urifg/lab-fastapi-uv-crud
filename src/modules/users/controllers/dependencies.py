from typing import Annotated

from fastapi import Depends

from src.core.database import DbSession
from src.modules.users.models.user_repository import UserRepository
from src.modules.users.services.users_service import UsersService


def get_user_repository(db: DbSession):
    return UserRepository(db)


UserRepositoryDep = Annotated[UserRepository, Depends(get_user_repository)]


def get_user_service(db: DbSession, user_repository: UserRepositoryDep):
    return UsersService(db, user_repository)


UserServiceDep = Annotated[UsersService, Depends(get_user_service)]
