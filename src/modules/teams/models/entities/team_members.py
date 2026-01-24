from sqlalchemy import (
    Column,
    ForeignKey,
    Integer,
    PrimaryKeyConstraint,
    Table,
    DateTime,
)
from sqlalchemy.dialects import postgresql

from src.core.database import Base


team_members = Table(
    "team_members",
    Base.metadata,
    Column(
        "user_id",
        postgresql.UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    ),
    Column(
        "team_id", Integer, ForeignKey("team.id", ondelete="CASCADE"), nullable=False
    ),
    Column("created_at", DateTime, nullable=False),
    PrimaryKeyConstraint("user_id", "team_id"),
)
