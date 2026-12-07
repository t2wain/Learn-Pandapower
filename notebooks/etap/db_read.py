import pathlib
import sqlite3
import pandas as pd


class ReportType:
    LF_LOAD_FLOW = "LF1S"
    SC_ANSI_3PH = "SA1S"
    SC_ANSI_30_CYCLE = "SA1S"


def read_all_tables(db_path: str) -> dict:
    with sqlite3.connect(db_path) as conn:
        # Get all table names
        tables = pd.read_sql_query(
            """
            SELECT name
            FROM sqlite_master
            WHERE type='table'
            ORDER BY name
            """,
            conn
        )["name"].tolist()

        # Load each table into a DataFrame
        dfs = {
            table: pd.read_sql_query(f'SELECT * FROM "{table}"', conn)
            for table in tables
        }
        return dfs


def read_table_from_reports(db_paths: list[str], table_name: str) -> pd.DataFrame:
    dfs = []

    for db_file in db_paths:
        conn = sqlite3.connect(db_file)

        try:
            df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)

            # Optional: track source database
            df["source_db"] = pathlib.Path(db_file).name

            dfs.append(df)

        finally:
            conn.close()

    # Combine all dataframes
    combined_df = pd.concat(dfs, ignore_index=True)
    return combined_df


def find_report_files(root_dir: str, file_ext: str) -> list[str]:
    report_dir = pathlib.Path(root_dir)

    rpt_type = f"*.{file_ext}"

    return [str(f) for f in report_dir.glob(rpt_type)]