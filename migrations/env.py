from alembic import context
from app.core.config import database_path
from app.database.models import Base
from app.database.session import make_engine

if context.is_offline_mode():
    raise RuntimeError("Use online migrations for this SQLite project")
path = database_path()
path.parent.mkdir(parents=True, exist_ok=True)
engine = make_engine(path)
with engine.connect() as connection:
    context.configure(connection=connection, target_metadata=Base.metadata, render_as_batch=True)
    with context.begin_transaction():
        context.run_migrations()
engine.dispose()
