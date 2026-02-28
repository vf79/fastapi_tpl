"""Template usado pelo Alembic para gerar revisoes."""

"""${message}"""

revision = ${repr(up_revision)}
down_revision = ${repr(down_revision)}
branch_labels = ${repr(branch_labels)}
depends_on = ${repr(depends_on)}

from alembic import op
import sqlalchemy as sa


def upgrade() -> None:
    """Aplica migracao."""
    ${upgrades if upgrades else "pass"}


def downgrade() -> None:
    """Reverte migracao."""
    ${downgrades if downgrades else "pass"}
