"""store password as bytes

Revision ID: 738eb1d076c3
Revises: c741891d2137
Create Date: 2026-01-17 12:19:57.423592

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "738eb1d076c3"
down_revision: Union[str, Sequence[str], None] = "c741891d2137"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.alter_column(
        "users",
        "password",
        type_=sa.LargeBinary,
        postgresql_using="password::bytea",
    )


def downgrade():
    op.alter_column(
        "users",
        "password",
        type_=sa.String,
        postgresql_using="encode(password, 'escape')",
    )
