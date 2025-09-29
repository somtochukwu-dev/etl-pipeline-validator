import pandas as pd
import sqlite3
from pathlib import Path

def save_csv(df: pd.DataFrame, path: str):
    """Write cleaned DataFrame to CSV"""
    df.to_csv(path, index=False)

def load_to_db(df: pd.DataFrame, db_path: Path):
    """Insert DataFrame into SQLite"""
    conn = sqlite3.connect(db_path)
    df.to_sql("customers", conn, if_exists="replace", index=False)
    conn.close()

