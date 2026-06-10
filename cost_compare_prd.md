# cost-compare-tool PRD（Python / SQLite / CSV・XLSX Import対応）

## Metadata

author: Mae Okada
version: 0.2.0
language: Python
db: SQLite
input_formats: CSV, XLSX
output_formats: CSV, XLSX

## Purpose
外注 vs 自家印刷のコスト比較と単価算出

## Tables
cases:
 - case_id TEXT PRIMARY KEY (human-friendly code, e.g. E001 for external, I001 for internal)
 - name TEXT
 - method TEXT (external | internal)
 - quantity INTEGER > 0

costs:
 - id INTEGER PRIMARY KEY AUTOINCREMENT
 - case_id TEXT FK
 - item TEXT
 - category TEXT (external | internal | shared)
 - amount INTEGER (0〜1000000000)

## Core SQL
SELECT c.case_id, c.name, c.method, c.quantity,
SUM(co.amount) as total_cost,
ROUND(SUM(co.amount)*1.0/c.quantity,2) as unit_cost
FROM cases c JOIN costs co ON c.case_id=co.case_id
GROUP BY c.case_id;

## Commands
init
import --file <path>
calc
export --format csv
export --format xlsx

## Libraries
sqlite3
pandas
openpyxl
argparse

## Summary
SQLite + Python CLIツール
