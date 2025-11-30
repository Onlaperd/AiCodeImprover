from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent.parent.parent
DATA_DIR = PROJECT_ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

class Settings(BaseSettings):
    google_api_key: str
    default_gemini_model: str = "gemini-2.5-flash-lite"
    cycle_gemini_model: str = "gemini-2.5-flash-lite"

    # Proper SQLAlchemy async URL for Windows
    sqlite_db_path: str = f"sqlite+aiosqlite:///{(DATA_DIR / 'app.sqlite3').as_posix()}"

    model_config = SettingsConfigDict(
        env_file=str(Path(__file__).resolve().parents[4] / ".env"),
        env_file_encoding="utf-8"
    )

settings = Settings()
