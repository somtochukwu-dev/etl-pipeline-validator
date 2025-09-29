import pytest
from etl.extract import extract_csv

def test_extract_csv_success(tmp_path):
    csv_file = tmp_path / "test.csv"
    csv_file.write_text("id,name,email,age,signup_date\n1,Alice,a@test.com,30,2023-01-01\n")
    df = extract_csv(csv_file)
    assert not df.empty
    assert list(df.columns) == ["id","name","email","age","signup_date"]

def test_extract_csv_file_not_found():
    with pytest.raises(FileNotFoundError):
        extract_csv("non_existent.csv")
