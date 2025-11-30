from pathlib import Path
from app.core.config import settings

# Convert to Path object
DB_PATH = Path(settings.sqlite_db_path)

# Ensure the 'data/' folder exists
DB_PATH.parent.mkdir(parents=True, exist_ok=True)

# Touch the SQLite file to ensure it exists
if not DB_PATH.exists():
    DB_PATH.touch()  # creates an empty SQLite file
