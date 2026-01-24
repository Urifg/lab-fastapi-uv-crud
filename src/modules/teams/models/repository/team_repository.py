from typing import Sequence
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.modules.common.repository import Repository
from src.modules.teams.models.entities.team import Team
from src.modules.users.models.user import User


class TeamRepository(Repository):

    def __init__(self, session: AsyncSession):
        super().__init__(session)

    async def get_all(self) -> Sequence[Team]:
        stmt = select(Team)

        result = await self.db.scalars(stmt)

        return result.all()

    async def get_by_id(self, team_id) -> Team | None:
        stmt = (
            select(Team).where(Team.id == team_id).options(selectinload(Team.members))
        )

        return await self.db.scalar(stmt)

    async def get_by_name(self, team_name: str) -> Team | None:
        stmt = select(Team).where(Team.name == team_name)

        return await self.db.scalar(stmt)

    async def create(self, team: Team) -> Team:
        self.db.add(team)
        await self.db.flush()
        await self.db.refresh(team)

        return team

    async def update(self, team: Team) -> None:
        await self.db.refresh(team)

    async def get_team_members(self, team_id: int) -> list[User]:
        team = await self.get_by_id(team_id)

        return team.members if team else []
