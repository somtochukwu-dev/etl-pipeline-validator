import pandas as pd
import great_expectations as ge
from great_expectations.validator.validator import Validator
from great_expectations.core.batch import Batch
from great_expectations.execution_engine import PandasExecutionEngine


def test_expectations():
    # Load raw CSV
    df = pd.read_csv("data/raw_customers.csv")

    # Create minimal DataContext (file-based in ./.great_expectations/)
    context = ge.get_context(mode="file", project_root_dir=".")

    # Execution engine + batch
    engine = PandasExecutionEngine()
    batch = Batch(data=df)
    validator = Validator(execution_engine=engine, batches=[batch])

    # Run expectations
    assert validator.expect_column_values_to_not_be_null("id").success
    assert validator.expect_column_values_to_match_regex("email", r"[^@]+@[^@]+\.[^@]+").success
    assert validator.expect_column_min_to_be_between("age", min_value=18).success
    assert validator.expect_column_values_to_not_be_null("signup_date").success
