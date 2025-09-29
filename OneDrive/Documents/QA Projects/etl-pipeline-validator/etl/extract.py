import pandas as pd

def extract_csv(path: str) -> pd.DataFrame:
    """Read CSV file into DataFrame"""
    return pd.read_csv(path)
