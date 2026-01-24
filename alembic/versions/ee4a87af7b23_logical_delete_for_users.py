"""logical delete for users

Revision ID: ee4a87af7b23
Revises: eefd3bd6a3bd
Create Date: 2026-01-13 17:08:40.199085

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "ee4a87af7b23"
down_revision: Union[str, Sequence[str], None] = "eefd3bd6a3bd"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "users",
        sa.Column(
            "is_deleted",
            sa.Boolean,
            nullable=False,
            server_default=sa.text("false"),
        ),
    )


def downgrade() -> None:
    op.drop_column("users", "is_deleted")
