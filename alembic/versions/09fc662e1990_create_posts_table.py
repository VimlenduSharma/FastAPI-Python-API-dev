"""create posts table

Revision ID: 09fc662e1990
Revises: 
Create Date: 2026-04-15 23:27:44.743928

"""
from typing import Sequence, Union

from alembic import op #object of alembi
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '09fc662e1990'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


#fn. for make the changes in the table
def upgrade() -> None:
    op.create_table('posts', sa.Column('id', sa.Integer(), nullable = False, primary_key = True), sa.Column('title', sa.String(), nullable = False))
    pass


#fn. to do a rollback on the made changes in the table
def downgrade() -> None:
    op.drop_table('posts')
    pass
