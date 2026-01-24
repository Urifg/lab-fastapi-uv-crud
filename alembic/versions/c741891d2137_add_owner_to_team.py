"""add owner to team

Revision ID: c741891d2137
Revises: ee4a87af7b23
Create Date: 2026-01-15 19:24:03.589071

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "c741891d2137"
down_revision: Union[str, Sequence[str], None] = "ee4a87af7b23"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("team", sa.Column("owner_id", sa.UUID(as_uuid=True), nullable=True))

    op.create_foreign_key(
        "fk_team_owner_id_user", "team", "users", ["owner_id"], ["id"]
    )


def downgrade() -> None:
    op.drop_constraint("fk_teams_owner_id_users", "team", type_="foreignkey")
    op.drop_column("team", "owner_id")
