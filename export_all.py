#!/usr/bin/env python3
"""Wrapper: initialize DB, optionally import file, calculate and export results.

Usage:
    python export_all.py --format xlsx --import-file compare_printing_price/examples/sample_data.xlsx
"""
import argparse
from pathlib import Path
import sys

from compare_printing_price.__main__ import init_db, import_file, calc, export_results


def main(argv=None):
    parser = argparse.ArgumentParser(description='One-click export wrapper')
    parser.add_argument('--db', default='data.db', help='Path to SQLite DB')
    parser.add_argument('--import-file', help='Path to CSV/XLSX to import before calculation')
    parser.add_argument('--format', choices=['csv', 'xlsx'], default='xlsx', help='Export format')
    parser.add_argument('--force-init', action='store_true', help='Force DB initialization')
    args = parser.parse_args(argv)

    db_path = Path(args.db)
    if args.force_init or not db_path.exists():
        init_db(db_path)

    if args.import_file:
        import_path = Path(args.import_file)
        if not import_path.exists():
            print('Import file not found:', import_path)
        else:
            import_file(db_path, import_path)

    df = calc(db_path)
    if df is None:
        print('No results to export')
        return 1
    export_results(df, args.format)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
