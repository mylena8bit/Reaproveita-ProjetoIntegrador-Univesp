from __future__ import annotations

import os

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, inspect, text

load_dotenv()


def get_engine(database_url: str | None = None):
    url = database_url or os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg2://reaproveita:reaproveita_dev@localhost:5432/reaproveita",
    )
    return create_engine(url, pool_pre_ping=True)


def _read_table(engine, table_name: str, columns: list[str]) -> pd.DataFrame:
    inspector = inspect(engine)
    if not inspector.has_table(table_name):
        return pd.DataFrame(columns=columns)

    query = text(f"SELECT {', '.join(columns)} FROM {table_name}")
    return pd.read_sql_query(query, engine)


def extract_operational_data(engine) -> dict[str, pd.DataFrame]:
    return {
        "donations": _read_table(
            engine,
            "donations",
            ["id", "category", "description", "quantity", "unit", "expiration_date", "location", "status", "institution_id", "created_at"],
        ),
        "institutions": _read_table(
            engine,
            "institutions",
            ["id", "name", "description", "address", "phone", "email", "created_at"],
        ),
        "destinations": _read_table(
            engine,
            "destinations",
            ["id", "donation_id", "institution_id", "quantity_destined", "destination_date", "observation", "created_at"],
        ),
    }