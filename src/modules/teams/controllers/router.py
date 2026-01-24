from typing import Annotated, List
from fastapi import APIRouter, Body, Path

from src.modules.teams.controllers.dependencies import TeamsServiceDep
from src.modules.teams.controllers.dtos.team_dto import CreateTeamDto, UpdateTeamDto
from src.modules.users.controllers.dtos.user_dto import UserDto


teams_router = APIRouter(prefix="/teams", tags=["teams"])


@teams_router.get("/")
async def get_all(teams_service: TeamsServiceDep):
    return await teams_service.get_all()


@teams_router.post("/")
async def create_team(
    new_team: Annotated[CreateTeamDto, Body()], teams_service: TeamsServiceDep
):
    return await teams_service.create_team(new_team)


@teams_router.put("/{team_id}")
async def update_team(
    team_id: Annotated[int, Path],
    new_team_values: Annotated[UpdateTeamDto, Body()],
    teams_service: TeamsServiceDep,
):
    return await teams_service.update_team(team_id, new_team_values)


@teams_router.get("/{team_id}")
async def get_by(team_id: Annotated[int, Path()], teams_service: TeamsServiceDep):
    return await teams_service.get_by_id(team_id)


@teams_router.get("/{team_id}/members", response_model=List[UserDto])
async def get_team_members(
    team_id: Annotated[int, Path()], teams_service: TeamsServiceDep
):
    return await teams_service.get_team_members(team_id)
