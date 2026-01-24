from typing import Sequence
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from src.modules.teams.controllers.dtos.team_dto import CreateTeamDto, UpdateTeamDto
from src.modules.teams.models.entities.team import Team
from src.modules.teams.models.repository.team_repository import TeamRepository
from src.modules.users.models.user import User
from src.modules.users.services.users_service import UsersService


class TeamService:
    def __init__(self, db: AsyncSession, users_service: UsersService):
        self.db = db
        self.users_service = users_service

        self.teams_repository = TeamRepository(self.db)

    async def get_all(self) -> Sequence[Team]:
        return await self.teams_repository.get_all()

    async def get_by_id(self, team_id: int) -> Team:
        team = await self.teams_repository.get_by_id(team_id)

        if not team:
            raise HTTPException(
                status_code=404, detail=f"Team not found by id {team_id}"
            )

        return team

    async def get_team_members(self, team_id: int) -> Sequence[User]:
        users = await self.teams_repository.get_team_members(team_id)

        return users

    async def create_team(self, new_team: CreateTeamDto) -> Team:
        await self.users_service.get_user_by(new_team.owner_id)

        team_with_requested_name = await self.teams_repository.get_by_name(
            new_team.name
        )

        if team_with_requested_name:
            raise HTTPException(
                status_code=409, detail=f"Team with name {new_team.name} already exists"
            )

        team = Team(name=new_team.name)
        team = await self.teams_repository.create(team)

        await self.db.commit()

        return team

    async def update_team(self, team_id: int, new_team_values: UpdateTeamDto) -> Team:
        team = await self.get_by_id(team_id)

        if new_team_values.owner_id:
            team.owner = self.users_service.get_user_by(new_team_values.owner_id)

        if new_team_values.name:
            if await self.teams_repository.get_by_name(new_team_values.name):
                raise HTTPException(
                    status_code=409,
                    detail=f"New team name {new_team_values.name} is already taken",
                )

            team.name = new_team_values.name

        await self.teams_repository.update(team)
        await self.db.commit()

        return team
