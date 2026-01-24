from datetime import datetime

from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.database import Base
from src.modules.teams.models.entities.team_members import team_members


class Team(Base):
    __tablename__ = "team"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    owner_id = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
    created_at: Mapped[datetime] = mapped_column(nullable=False)

    owner: Mapped["User"] = relationship("User", foreign_keys=[owner_id])  # type: ignore
    members: Mapped[list["User"]] = relationship(  # type: ignore
        "User",
        secondary=team_members,
        back_populates="teams",
    )
