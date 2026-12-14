# Project 03: Personal Expense Tracker with CSV

## How to Run
1. Open the terminal in the project folder.
2. Run the script using:
   ```bash
   python project_03.py
   ```
3. Use the menu options (1–5) to add expenses, view all records, filter by category/month, or view category totals.

## Example CSV Format (`expenses.csv`)
```csv
date,category,description,amount
2026-10-02,Food,Morning breakfast and coffee,150.00
2026-10-05,Travel,Bus pass renewal,450.00
```

## Problem Fixed During Development
- **Windows Blank Rows in CSV:** Initially, writing rows to `expenses.csv` on Windows added extra blank lines between records. Adding `newline=""` inside `open(FILE, "a", newline="", encoding="utf-8")` fixed the issue and kept the CSV clean.
