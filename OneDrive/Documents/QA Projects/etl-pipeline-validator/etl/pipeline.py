from pathlib import Path
from etl.extract import extract_csv
from etl.transform import clean_data
from etl.load import save_csv, load_to_db

def run_pipeline(raw_path: str, clean_path: str, db_path: str):
    df = extract_csv(raw_path)
    clean_df = clean_data(df)
    save_csv(clean_df, clean_path)
    load_to_db(clean_df, Path(db_path))
    return clean_df

if __name__ == "__main__":
    run_pipeline("data/raw_customers.csv", "data/cleaned_customers.csv", "data/pipeline.db")
