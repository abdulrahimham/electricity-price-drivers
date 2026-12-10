from pathlib import Path

import duckdb
import pandas as pd

DATABASE_PATH = Path("data/electricity.duckdb")


def save_raw_table(rows, table_name):
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    rows_dataframe = pd.DataFrame(rows)

    with duckdb.connect(str(DATABASE_PATH)) as connection:
        connection.execute("CREATE SCHEMA IF NOT EXISTS raw")
        connection.register("rows_dataframe", rows_dataframe)
        connection.execute(f"CREATE OR REPLACE TABLE raw.{table_name} AS SELECT *, current_timestamp AS loaded_at FROM rows_dataframe")
        row_count = connection.execute(f"SELECT COUNT(*) FROM raw.{table_name}").fetchone()[0]

    print(f"Saved {row_count} rows to raw.{table_name}")