from typing import TYPE_CHECKING, List, Optional
from uuid import UUID
from pydantic import BaseModel, Field

if TYPE_CHECKING:
    from src.modules.users.controllers.dtos.user_dto import UserDto


class TeamDto(BaseModel):
    id: int
    name: str
    owner: "UserDto"
    users: List["UserDto"]


class CreateTeamDto(BaseModel):
    name: str = Field(min_length=5)
    owner_id: UUID


class UpdateTeamDto(BaseModel):
    name: Optional[str] = Field(min_length=5)
    owner_id: Optional[UUID]
