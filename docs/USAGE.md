# Usage Guide — cost-compare-tool

This document explains how to use the CLI and project structure.

Prerequisites
- Python 3.8+
- Install dependencies:

```bash
pip install -r requirements.txt
```

Commands

- Initialize local SQLite database (creates `data.db` by default):

```bash
python -m compare_printing_price init
```

- Import CSV or XLSX data. The importer will try to detect whether a sheet is `cases` or `costs` by column names. You can force a table via `--table`.

```bash
python -m compare_printing_price import --file sample.xlsx
```

- Calculate unit costs and print results; also writes `last_results.csv`:

```bash
python -m compare_printing_price calc
```

- Export results to CSV or XLSX (runs calc then exports):

```bash
python -m compare_printing_price export --format xlsx

One-click export (Windows):

1. Generate sample XLSX (optional):

```bash
python -m compare_printing_price.examples.generate_examples
```

2. Double-click `export_one_click.bat` in the project root to run init, import the generated `sample_data.xlsx`, calculate and export `results.xlsx`.
```

Notes
- Input Excel files with multiple sheets are supported. If a sheet has columns `name`, `method`, `quantity` it will import into `cases`. Sheets with `item`, `amount`, `case_id` will import into `costs`.
- The database file defaults to `data.db`. Use `--db` to specify a different path for all commands.

- `case_id` is a text code and must be present in `costs` rows to associate costs with cases.
	Use the prefix `E` for external cases and `I` for internal cases (for example `E001`, `I001`).

Example workflow

1. `python -m compare_printing_price init`
2. `python -m compare_printing_price import --file data.xlsx`
3. `python -m compare_printing_price calc`
4. `python -m compare_printing_price export --format csv`
