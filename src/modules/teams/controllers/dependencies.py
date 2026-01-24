from typing import Annotated
from fastapi import Depends

from src.core.database import DbSession
from src.modules.teams.services.teams_service import TeamService
from src.modules.users.controllers.dependencies import UserServiceDep


def get_teams_service(db: DbSession, users_service: UserServiceDep):
    return TeamService(db, users_service)


TeamsServiceDep = Annotated[TeamService, Depends(get_teams_service)]
