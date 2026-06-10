import argparse
import sqlite3
from pathlib import Path
import pandas as pd
import sys

DB_DEFAULT = Path("data.db")

CREATE_CASES = """
CREATE TABLE IF NOT EXISTS cases (
    case_id TEXT PRIMARY KEY,
  name TEXT,
  method TEXT,
  quantity INTEGER
);
"""

CREATE_COSTS = """
CREATE TABLE IF NOT EXISTS costs (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
    case_id TEXT,
  item TEXT,
  category TEXT,
  amount INTEGER
);
"""

CORE_SQL = """
SELECT c.case_id, c.name, c.method, c.quantity,
SUM(co.amount) as total_cost,
ROUND(SUM(co.amount)*1.0/c.quantity,2) as unit_cost
FROM cases c JOIN costs co ON c.case_id=co.case_id
GROUP BY c.case_id;
"""


def init_db(db_path: Path):
    conn = sqlite3.connect(str(db_path))
    cur = conn.cursor()
    cur.executescript(CREATE_CASES)
    cur.executescript(CREATE_COSTS)
    conn.commit()
    conn.close()
    print(f"Initialized database at {db_path}")


def reset_db(db_path: Path, reinit: bool = False):
    if db_path.exists():
        try:
            db_path.unlink()
            print(f"Removed database file {db_path}")
        except Exception as e:
            print(f"Failed to remove {db_path}: {e}")
            return
    else:
        print(f"Database file not found: {db_path}")

    if reinit:
        init_db(db_path)


def import_file(db_path: Path, file_path: Path, table: str = None):
    if not file_path.exists():
        print("File not found:", file_path)
        return
    ext = file_path.suffix.lower()
    if ext in ('.csv',):
        df = pd.read_csv(file_path)
        sheets = {'data': df}
    elif ext in ('.xlsx', '.xls'):
        xls = pd.ExcelFile(file_path)
        sheets = {name: xls.parse(name) for name in xls.sheet_names}
    else:
        print("Unsupported file type:", ext)
        return

    conn = sqlite3.connect(str(db_path))
    for name, df in sheets.items():
        target = table
        # try to autodetect
        cols = set(df.columns.str.lower())
        if not target:
            if {'name', 'method', 'quantity'} <= cols:
                target = 'cases'
            elif {'case_id', 'item', 'amount'} <= cols or {'item', 'category', 'amount'} <= cols:
                target = 'costs'
            else:
                target = 'costs'

        # normalize columns for SQLite
        df.columns = [c.strip() for c in df.columns]
        try:
            df.to_sql(target, conn, if_exists='append', index=False)
            print(f"Imported sheet '{name}' into table '{target}' ({len(df)} rows)")
        except Exception as e:
            print(f"Failed to import sheet '{name}' -> {e}")

    conn.commit()
    conn.close()


def calc(db_path: Path):
    conn = sqlite3.connect(str(db_path))
    try:
        df = pd.read_sql_query(CORE_SQL, conn)
    except Exception as e:
        print("Calculation failed:", e)
        conn.close()
        return None
    conn.close()
    if df is None or df.empty:
        print("No results (check data)")
        return df
    print(df.to_string(index=False))
    df.to_csv('last_results.csv', index=False)
    return df


def export_results(df, fmt: str):
    fmt = fmt.lower()
    if df is None or df.empty:
        print("No results to export")
        return
    if fmt == 'csv':
        df.to_csv('results.csv', index=False)
        print('Wrote results.csv')
    elif fmt == 'xlsx':
        df.to_excel('results.xlsx', index=False)
        print('Wrote results.xlsx')
    else:
        print('Unsupported export format:', fmt)


def main(argv=None):
    parser = argparse.ArgumentParser(prog='compare_printing_price')
    sub = parser.add_subparsers(dest='cmd')

    sub_init = sub.add_parser('init')
    sub_init.add_argument('--db', default=str(DB_DEFAULT))

    sub_imp = sub.add_parser('import')
    sub_imp.add_argument('--file', required=True)
    sub_imp.add_argument('--db', default=str(DB_DEFAULT))
    sub_imp.add_argument('--table', required=False)

    sub_calc = sub.add_parser('calc')
    sub_calc.add_argument('--db', default=str(DB_DEFAULT))

    sub_export = sub.add_parser('export')
    sub_export.add_argument('--format', choices=['csv', 'xlsx'], required=True)
    sub_export.add_argument('--db', default=str(DB_DEFAULT))

    sub_reset = sub.add_parser('reset')
    sub_reset.add_argument('--db', default=str(DB_DEFAULT))
    sub_reset.add_argument('--reinit', action='store_true', help='Recreate the DB after removing it')

    args = parser.parse_args(argv)

    if args.cmd == 'init':
        init_db(Path(args.db))
    elif args.cmd == 'import':
        import_file(Path(args.db), Path(args.file), args.table)
    elif args.cmd == 'calc':
        calc(Path(args.db))
    elif args.cmd == 'export':
        df = calc(Path(args.db))
        if df is not None:
            export_results(df, args.format)
    elif args.cmd == 'reset':
        reset_db(Path(args.db), args.reinit)
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
