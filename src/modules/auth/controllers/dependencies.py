from typing import Annotated

from fastapi import Depends
from src.core.database import DbSession
from src.modules.auth.services.auth_service import AuthService
from src.modules.users.controllers.dependencies import UserRepositoryDep


def get_auth_service(db: DbSession, user_repository: UserRepositoryDep) -> AuthService:
    return AuthService(db, user_repository)


AuthServiceDep = Annotated[AuthService, Depends(get_auth_service)]
