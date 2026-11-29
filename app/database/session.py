from pathlib import Path
from sqlalchemy import create_engine, event
from sqlalchemy.engine import URL

def make_engine(path: Path):
    engine = create_engine(URL.create("sqlite", database=str(path)))
    @event.listens_for(engine, "connect")
    def enable_foreign_keys(connection, _record):
        cursor = connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()
    return engine
