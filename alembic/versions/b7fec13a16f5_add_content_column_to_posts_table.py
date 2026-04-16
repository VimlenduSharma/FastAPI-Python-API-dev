"""add content column to posts table

Revision ID: b7fec13a16f5
Revises: 09fc662e1990
Create Date: 2026-04-16 00:18:05.268291

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b7fec13a16f5'
down_revision: Union[str, None] = '09fc662e1990'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts', sa.Column('content', sa.String(), nullable = False))
    pass


def downgrade() -> None:
    op.drop_column('posts', 'content')
    pass
