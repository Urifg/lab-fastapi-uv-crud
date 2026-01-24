"""create user table

Revision ID: f944724a6ba7
Revises:
Create Date: 2026-01-12 16:03:16.093514

"""

import uuid

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# revision identifiers, used by Alembic.
revision: str = "f944724a6ba7"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

user_role = postgresql.ENUM("ADMIN", "USER", name="roles_enum")


def upgrade() -> None:

    op.create_table(
        "users",
        sa.Column(
            "id", postgresql.UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
        ),
        sa.Column("email", sa.String(100), unique=True, nullable=False),
        sa.Column("username", sa.String(50)),
        sa.Column("role", user_role, server_default="USER"),
        sa.Column("password", sa.String, nullable=False),
    )


def downgrade() -> None:
    bind = op.get_bind()

    op.drop_table("users")

    user_role.drop(bind, checkfirst=True)
