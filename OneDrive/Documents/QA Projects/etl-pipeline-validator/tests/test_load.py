import pandas as pd
import sqlite3
from etl.load import load_to_db, save_csv

def test_load_to_db(tmp_path):
    db_file = tmp_path / "test.db"
    df = pd.DataFrame([{"id":1,"name":"Alice","email":"a@test.com","age":30,"signup_date":"2023-01-01"}])
    load_to_db(df, db_file)

    conn = sqlite3.connect(db_file)
    count = conn.execute("SELECT COUNT(*) FROM customers").fetchone()[0]
    conn.close()

    assert count == 1

def test_save_csv(tmp_path):
    csv_file = tmp_path / "clean.csv"
    df = pd.DataFrame([{"id":1,"name":"Alice","email":"a@test.com","age":30,"signup_date":"2023-01-01"}])
    save_csv(df, csv_file)
    assert csv_file.exists()
    assert "Alice" in csv_file.read_text()
