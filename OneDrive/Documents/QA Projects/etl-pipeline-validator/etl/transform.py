import pandas as pd
import re

EMAIL_REGEX = re.compile(r"[^@]+@[^@]+\.[^@]+")

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Apply ETL cleaning rules"""
    df = df.dropna(subset=["name", "email"])
    df = df[df["email"].apply(lambda x: bool(EMAIL_REGEX.match(str(x))))]
    df = df[df["age"].fillna(0).astype(int) >= 18]
    df["signup_date"] = pd.to_datetime(df["signup_date"], errors="coerce")
    df = df.dropna(subset=["signup_date"])
    return df
