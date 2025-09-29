import pandas as pd
import pytest
from etl.transform import clean_data

def test_invalid_email_removed():
    df = pd.DataFrame([{"id": 2, "name": "Bob", "email": "bad-email", "age": 25, "signup_date": "2023-01-01"}])
    result = clean_data(df)
    assert result.empty

def test_underage_removed():
    df = pd.DataFrame([{"id": 3, "name": "Charlie", "email": "c@test.com", "age": 17, "signup_date": "2023-01-01"}])
    result = clean_data(df)
    assert result.empty

@pytest.mark.parametrize("date_str,valid", [
    ("2023-01-01", True),
    ("2022-14-05", False)
])
def test_date_validation(date_str, valid):
    df = pd.DataFrame([{"id": 4, "name": "Test", "email": "t@test.com", "age": 25, "signup_date": date_str}])
    result = clean_data(df)
    assert (not result.empty) == valid
