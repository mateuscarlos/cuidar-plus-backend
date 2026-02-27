"""Add indexes to inventory_items category and status columns

Revision ID: 003_add_inventory_indexes
Revises: 002_add_index_to_reports_generated_by
Create Date: 2026-02-13 11:00:00.000000

"""
from alembic import op

# revision identifiers, used by Alembic.
revision = '003_add_inventory_indexes'
down_revision = '002_add_index_to_reports_generated_by'
depends_on = None


def upgrade():
    # Create index on category column in inventory_items table
    op.create_index('ix_inventory_items_category', 'inventory_items', ['category'], unique=False)

    # Create index on status column in inventory_items table
    op.create_index('ix_inventory_items_status', 'inventory_items', ['status'], unique=False)


def downgrade():
    # Drop indexes
    op.drop_index('ix_inventory_items_status', table_name='inventory_items')
    op.drop_index('ix_inventory_items_category', table_name='inventory_items')
