"""your message

Revision ID: 31a4d09f4986
Revises: 9f7e25d51b21
Create Date: 2025-09-17 15:05:43.438912

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '31a4d09f4986'
down_revision: Union[str, None] = '9f7e25d51b21'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
