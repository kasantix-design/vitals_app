"""La til medication_id i SideEffect

Revision ID: 6f78aba7d020
Revises: 1ae8c5935357
Create Date: 2025-12-26 19:22:02.188545
"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '6f78aba7d020'
down_revision = '1ae8c5935357'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('bivirkninger', schema=None) as batch_op:
        batch_op.add_column(sa.Column('medication_id', sa.Integer(), nullable=True))
        batch_op.create_foreign_key(
            'fk_bivirkninger_medication_id',  # 💡 constraint-navn lagt til
            'medisiner',
            ['medication_id'],
            ['id']
        )


def downgrade():
    with op.batch_alter_table('bivirkninger', schema=None) as batch_op:
        batch_op.drop_constraint('fk_bivirkninger_medication_id', type_='foreignkey')
        batch_op.drop_column('medication_id')
