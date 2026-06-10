from pathlib import Path
import os

from dotenv import load_dotenv


ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_RAW_DIR = ROOT_DIR / "data" / "raw"
SQL_DIR = ROOT_DIR / "sql"


def get_database_url() -> str:
    load_dotenv(ROOT_DIR / ".env")
    return os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg://postgres:postgres@localhost:5434/retailflow",
    )
