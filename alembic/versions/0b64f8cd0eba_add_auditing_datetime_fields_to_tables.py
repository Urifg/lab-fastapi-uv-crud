"""add auditing datetime fields to tables

Revision ID: 0b64f8cd0eba
Revises: 738eb1d076c3
Create Date: 2026-01-20 15:11:30.894494

"""

from datetime import datetime
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "0b64f8cd0eba"
down_revision: Union[str, Sequence[str], None] = "738eb1d076c3"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    created_at_column = sa.Column(
        "created_at", sa.DateTime, nullable=False, server_default=sa.func.now()
    )

    op.add_column("users", created_at_column)
    op.add_column("team_members", created_at_column)
    op.add_column("team", created_at_column)


def downgrade() -> None:
    op.drop_column("users", "created_at")
    op.drop_column("team_members", "created_at")
    op.drop_column("team", "created_at")
