from uuid import UUID
from pydantic import BaseModel, EmailStr, Field

from src.modules.teams.controllers.dtos.team_dto import TeamDto
from src.modules.users.models.role import Role


class BaseUserDto(BaseModel):
    email: EmailStr
    username: str = Field(min_length=3)
    role: Role | None


class UserDto(BaseUserDto):
    id: UUID


class UserDetailDto(UserDto):
    teams: list[TeamDto]


class CreateUserBody(BaseUserDto):
    password: str = Field(min_length=8)


class UpdateUserBody(BaseUserDto):
    pass
