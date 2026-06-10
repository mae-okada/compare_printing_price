# compare_printing_price

Compare printing job costs and export unit-cost results.

This small CLI tool imports case and cost data (CSV/XLSX) into a local
SQLite database, computes total and per-unit costs for each case, and
exports the results to CSV or XLSX.

**Key features**

- Initialize a local SQLite database (`data.db` by default).
- Import sheets from CSV or Excel files; auto-detects `cases` vs `costs`.
- Calculate total cost and unit cost per case and save `last_results.csv`.
- Export results to `results.csv` or `results.xlsx`.
- Helper script `export_all.py` and an example generator in
	`compare_printing_price/examples/` for quick demos.

## Requirements

- Python 3.8+
- Install dependencies:

```bash
pip install -r requirements.txt
```

## CLI Usage

Run commands via the module entry point `compare_printing_price`:

- Initialize the database:

```bash
python -m compare_printing_price init --db data.db
```

- Import a file (CSV or Excel). The importer will try to detect whether
	a sheet represents `cases` or `costs` by column names; use `--table`
	to force a target table.

```bash
python -m compare_printing_price import --file data.xlsx --db data.db
```

- Calculate and print results (also writes `last_results.csv`):

```bash
python -m compare_printing_price calc --db data.db
```

- Export results (runs `calc` first):

```bash
python -m compare_printing_price export --format xlsx --db data.db
```

## Quick demo / One-click export

Generate example input and run the one-click exporter:

```bash
python -m compare_printing_price.examples.generate_examples
python export_all.py --import-file compare_printing_price/examples/sample_data.xlsx --format xlsx
```

On Windows you can run `export_one_click.bat` in the project root to
perform init, import the generated sample, calculate and export results.

## Project layout

- `compare_printing_price/` — CLI package and logic
- `compare_printing_price/examples/` — sample CSVs and generator
- `export_all.py` — convenience wrapper to init/import/calc/export
- `last_results.csv` — output of the last `calc` run

## Notes

- Input Excel files with multiple sheets are supported. Sheets with

 - Input Excel files with multiple sheets are supported. Sheets with
	columns like `name, method, quantity` are treated as `cases`. Sheets
	with `case_id, item, amount` or `item, category, amount` are treated
	 as `costs`. Note: `case_id` is a text code (e.g. `E001` for external,
		`I001` for internal), not an incrementing integer.
- Use `--db` to point commands at a different SQLite database file.

## Contributing

Bug reports and small improvements are welcome. For quick testing,
use the example generator and `export_all.py` workflow described above.

---
Updated README to reflect current CLI features and usage.
