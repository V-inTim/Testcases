"""create devices and batteries tables

Revision ID: 43aa1c78445f
Revises:
Create Date: 2025-10-25 01:13:16.774528

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '43aa1c78445f'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        'devices',
        sa.Column('id', sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column('name', sa.String(length=100), unique=True, nullable=False),
        sa.Column('firmware_version', sa.String(length=50), nullable=False),
        sa.Column('is_enabled', sa.Boolean(),
                  nullable=False, server_default=sa.text('true')),
        sa.Column('created_at', sa.DateTime(),
                  server_default=sa.text('now()')),
        sa.Column('updated_at', sa.DateTime(),
                  server_default=sa.text('now()'), onupdate=sa.text('now()')),
    )

    op.create_table(
        'batteries',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('name', sa.String(length=100), unique=True, nullable=False),
        sa.Column('nominal_voltage', sa.Numeric(5, 2), nullable=False),
        sa.Column('remaining_capacity', sa.Numeric(8, 2), nullable=False),
        sa.Column('service_life', sa.Integer(), nullable=False),
        sa.Column('created_at', sa.DateTime(),
                  server_default=sa.text('now()')),
        sa.Column('updated_at', sa.DateTime(),
                  server_default=sa.text('now()'), onupdate=sa.text('now()')),
        sa.Column('device_id', sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(['device_id'], ['devices.id'],
                                ondelete='SET NULL'),
    )

    op.create_index('ix_devices_id', 'devices', ['id'])
    op.create_index('ix_devices_name', 'devices', ['name'])

    op.create_index('ix_batteries_id', 'batteries', ['id'])


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index('ix_batteries_id', 'batteries')
    op.drop_index('ix_devices_id', 'devices')
    op.drop_index('ix_devices_name', 'devices')

    op.drop_table('batteries')
    op.drop_table('devices')
