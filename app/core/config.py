import os
from pathlib import Path

def database_path() -> Path:
    return Path(os.environ.get("HOME_DB_PATH", "data/home.db")).resolve()
