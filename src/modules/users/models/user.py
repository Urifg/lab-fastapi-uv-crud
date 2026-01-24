from typing import List
import uuid

from sqlalchemy import LargeBinary, String
from sqlalchemy import Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects import postgresql

from src.core.database import Base
from src.modules.teams.models.entities.team import Team
from src.modules.teams.models.entities.team_members import team_members
from src.modules.users.models.role import Role


class User(Base):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(
        postgresql.UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    email: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    username: Mapped[str] = mapped_column(String(50))
    role: Mapped[Role] = mapped_column(
        SQLEnum(Role, name="roles_enum"),
        nullable=False,
        server_default=Role.USER.value,
    )
    password: Mapped[bytes] = mapped_column(LargeBinary, nullable=False)
    teams: Mapped[List[Team]] = relationship(  # type: ignore
        Team, secondary=team_members, back_populates="members"
    )
    owned_teams: Mapped[List[Team]] = relationship("Team", back_populates="owner")

    def __repr__(self):
        return f"User(id={self.id!r}, email={self.email!r}, role={self.role!r})"
