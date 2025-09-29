import sqlite3
from pathlib import Path
from etl.pipeline import run_pipeline

def test_full_pipeline(tmp_path):
    raw_path = "data/raw_customers.csv"
    clean_path = tmp_path / "clean.csv"
    db_path = tmp_path / "test.db"

    clean_df = run_pipeline(raw_path, clean_path, db_path)

    assert clean_path.exists()
    conn = sqlite3.connect(db_path)
    rows = conn.execute("SELECT COUNT(*) FROM customers").fetchone()[0]
    conn.close()
    assert rows == len(clean_df)
