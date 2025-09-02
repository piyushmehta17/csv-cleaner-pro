import argparse
import pandas as pd
import yaml

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from cleaner.utils import apply_rules, generate_report


#from cleaner.utils import apply_rules, generate_report

def main():
    parser = argparse.ArgumentParser(description="CSV Cleaner Pro")
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--report", required=True)
    args = parser.parse_args()

    df = pd.read_csv(args.input)
    with open(args.config) as f:
        config = yaml.safe_load(f)

    cleaned_df, report_data = apply_rules(df, config["cleaning_rules"])
    cleaned_df.to_csv(args.output, index=False)
    generate_report(report_data, args.report)

if __name__ == "__main__":
    main()
