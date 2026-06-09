"""Generate a sample XLSX file from the example CSVs.

Usage:
    python examples/generate_examples.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).parent

def main():
    cases_csv = ROOT / 'cases.csv'
    costs_csv = ROOT / 'costs.csv'
    out_xlsx = ROOT / 'sample_data.xlsx'

    df_cases = pd.read_csv(cases_csv)
    df_costs = pd.read_csv(costs_csv)

    with pd.ExcelWriter(out_xlsx, engine='openpyxl') as w:
        df_cases.to_excel(w, sheet_name='cases', index=False)
        df_costs.to_excel(w, sheet_name='costs', index=False)

    print(f'Wrote {out_xlsx}')
    return out_xlsx


if __name__ == '__main__':
    main()
