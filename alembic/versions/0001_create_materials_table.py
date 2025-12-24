"""create materials table

Revision ID: 0001_create_materials_table
Revises: 
Create Date: 2025-12-24 00:00:00.000000
"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '0001_create_materials_table'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        'materials',
        sa.Column('material_number', sa.String(length=32), primary_key=True, nullable=False),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('region', sa.String(length=32), nullable=False, index=True),
    )
    op.create_index(op.f('ix_materials_region'), 'materials', ['region'], unique=False)


def downgrade() -> None:
    op.drop_index(op.f('ix_materials_region'), table_name='materials')
    op.drop_table('materials')
