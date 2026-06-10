Example data for the cost-compare-tool

Files:
- `cases.csv` — example `cases` table rows (includes `case_id` primary key)
- `costs.csv` — example `costs` table rows (includes `id` primary key and `case_id` FK)
 - `cases.csv` — example `cases` table rows (includes `case_id` text code primary key, e.g. E001/I001)
 - `costs.csv` — example `costs` table rows (includes `id` primary key and `case_id` FK referencing text codes)
- `generate_examples.py` — generates `sample_data.xlsx` (two sheets: `cases`, `costs`)

Generate XLSX:

```bash
python -m compare_printing_price.examples.generate_examples
```
