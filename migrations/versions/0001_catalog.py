from alembic import op
import sqlalchemy as sa

revision = "0001_catalog"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table("categories", sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(100), nullable=False, unique=True),
        sa.Column("position", sa.Integer(), nullable=False))
    op.create_table("applications", sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(150), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("url", sa.Text(), nullable=False),
        sa.Column("category_id", sa.Integer(), sa.ForeignKey("categories.id"), nullable=False),
        sa.Column("visibility", sa.String(12), nullable=False, server_default="private"),
        sa.Column("enabled", sa.Boolean(), nullable=False, server_default="0"),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.Column("icon", sa.String(32), nullable=False),
        sa.CheckConstraint("visibility IN ('public', 'private', 'admin')"))

def downgrade():
    op.drop_table("applications")
    op.drop_table("categories")
