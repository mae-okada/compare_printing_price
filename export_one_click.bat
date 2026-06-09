@echo off
REM One-click wrapper to init, import sample data, calc and export to XLSX
python export_all.py --force-init --import-file compare_printing_price\examples\sample_data.xlsx --format xlsx
pause
