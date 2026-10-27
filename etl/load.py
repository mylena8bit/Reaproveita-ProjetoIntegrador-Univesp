from __future__ import annotations

from sqlalchemy import text


def load_analytics(engine, transformed: dict[str, object]) -> None:
    with engine.begin() as connection:
        connection.execute(text("CREATE SCHEMA IF NOT EXISTS analytics"))

    for table_name in ["dim_alimento", "dim_instituicao", "dim_tempo", "fato_doacoes"]:
        table = transformed.get(table_name)
        if table is None or table.empty:
            continue
        table.to_sql(
            table_name,
            engine,
            schema="analytics",
            if_exists="replace",
            index=False,
        )