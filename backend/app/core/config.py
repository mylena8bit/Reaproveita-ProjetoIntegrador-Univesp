from functools import lru_cache
import os


@lru_cache
def get_settings() -> dict[str, str]:
    return {
        "database_url": os.getenv(
            "DATABASE_URL",
            "postgresql+psycopg2://reaproveita:reaproveita_dev@localhost:5432/reaproveita",
        ),
        "cors_origins": os.getenv(
            "CORS_ORIGINS",
            "http://localhost:5173,http://127.0.0.1:5173",
        ),
    }