Example data for the cost-compare-tool

Files:
- `cases.csv` — example `cases` table rows (includes `case_id` primary key)
- `costs.csv` — example `costs` table rows (includes `id` primary key and `case_id` FK)
- `generate_examples.py` — generates `sample_data.xlsx` (two sheets: `cases`, `costs`)

Generate XLSX:

```bash
python -m compare_printing_price.examples.generate_examples
```
