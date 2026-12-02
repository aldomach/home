from alembic import op
import sqlalchemy as sa

revision = "0002_auth"
down_revision = "0001_catalog"
branch_labels = None
depends_on = None

def upgrade():
    op.create_table("users", sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("username", sa.String(80), nullable=False, unique=True),
        sa.Column("password_hash", sa.Text(), nullable=False),
        sa.Column("role", sa.String(12), nullable=False),
        sa.Column("enabled", sa.Boolean(), nullable=False),
        sa.CheckConstraint("role IN ('user', 'admin')"))
    op.create_table("login_sessions", sa.Column("token_hash", sa.String(64), primary_key=True),
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("expires_at", sa.Integer(), nullable=False),
        sa.Column("csrf_token", sa.String(64), nullable=False))
    op.create_index("ix_login_sessions_user_id", "login_sessions", ["user_id"])
    op.create_table("login_attempts", sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("bucket", sa.String(64), nullable=False),
        sa.Column("created_at", sa.Integer(), nullable=False))
    op.create_index("ix_login_attempts_bucket", "login_attempts", ["bucket"])
    op.create_index("ix_login_attempts_created_at", "login_attempts", ["created_at"])

def downgrade():
    op.drop_table("login_attempts")
    op.drop_table("login_sessions")
    op.drop_table("users")
