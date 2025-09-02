import pandas as pd

def apply_rules(df, rules):
    report = []
    for rule in rules:
        action = rule["action"]

        if action == "trim_whitespace":
            for col in rule["columns"]:
                df.loc[:, col] = df[col].astype(str).str.strip()
                report.append(f"Trimmed whitespace in {col}")

        elif action == "remove_duplicates":
            before = len(df)
            df = df.drop_duplicates().copy()
            after = len(df)
            report.append(f"Removed {before - after} duplicates")

        elif action == "fill_missing":
            col = rule["column"]
            val = rule["value"]
            missing = df[col].isna().sum()
            df.loc[:, col] = df[col].fillna(val)
            report.append(f"Filled {missing} missing values in {col} with {val}")

        elif action == "convert_dtype":
            col = rule["column"]
            dtype = rule["dtype"]
            # Remove $, commas etc before conversion
            df.loc[:, col] = (
                df[col].astype(str)
                .str.replace(r'[\$,]', '', regex=True)
                .replace("None", "0")
                .astype(dtype)
            )
            report.append(f"Converted {col} to {dtype}")

        elif action == "parse_dates":
            col = rule["column"]
            df.loc[:, col] = pd.to_datetime(df[col], errors="coerce")
            report.append(f"Parsed {col} as datetime")

    return df, report


def generate_report(report, path):
    with open(path, "w") as f:
        f.write("# Cleaning Report\n\n")
        for line in report:
            f.write(f"- {line}\n")
