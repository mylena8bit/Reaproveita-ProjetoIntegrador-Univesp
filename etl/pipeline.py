from __future__ import annotations

import argparse
import os

from dotenv import load_dotenv

from extract import extract_operational_data, get_engine
from load import load_analytics
from transform import transform_operational_data


def run_pipeline(database_url: str | None = None) -> dict[str, int]:
    load_dotenv()
    engine = get_engine(database_url)
    extracted = extract_operational_data(engine)
    transformed = transform_operational_data(extracted)
    load_analytics(engine, transformed)
    return {name: len(frame) for name, frame in transformed.items() if isinstance(frame, object) and hasattr(frame, "shape")}


def main() -> None:
    parser = argparse.ArgumentParser(description="Executa o pipeline ETL do Reaproveita.")
    parser.add_argument("--database-url", default=os.getenv("DATABASE_URL"), help="URL do PostgreSQL.")
    args = parser.parse_args()

    summary = run_pipeline(args.database_url)
    print("ETL concluído:")
    for table_name, row_count in summary.items():
        print(f"- {table_name}: {row_count} linhas")


if __name__ == "__main__":
    main()