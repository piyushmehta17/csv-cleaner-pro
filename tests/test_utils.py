import pandas as pd
from cleaner.utils import apply_rules

def test_trim_and_fill():
    df = pd.DataFrame({
        "Customer": [" Alice ", "Bob"],
        "Amount": [None, "$100"]
    })
    rules = [
        {"action": "trim_whitespace", "columns": ["Customer"]},
        {"action": "fill_missing", "column": "Amount", "value": "0"},
        {"action": "convert_dtype", "column": "Amount", "dtype": "float"}
    ]
    cleaned, report = apply_rules(df, rules)
    assert cleaned["Customer"].iloc[0] == "Alice"
    assert cleaned["Amount"].iloc[0] == 0.0
    assert isinstance(cleaned["Amount"].iloc[1], float)
