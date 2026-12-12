# Console Expense & Notes Tracker

A modular Python command-line application for logging expenses and quick text notes, calculating running expense totals, and saving data to local files.

## Features
- **Input Validation (`validators.py`)**: Validates numeric amounts (`math` checks, positive numbers), dates (`datetime` formatting with today as default), and text notes.
- **File Persistence (`storage.py`)**: Appends expense records to a CSV file and text notes to a plain-text log using `with` context managers and `try`/`except` error handling.
- **Summary Reporting (`reports.py`)**: Reads expense lines and computes entry count, total spent, average spend, highest entry, and `math.ceil` / `math.floor` values.
- **Interactive Menu (`main.py`)**: Provides a menu loop (`1`–`5`) with session start timestamping (`datetime`) and an `if __name__ == "__main__":` entry point.

## Project Structure
```text
expense_tracker/
├── main.py          # Interactive CLI menu and entry point
├── validators.py    # Input parsing and validation helpers
├── storage.py       # File reading and appending (CSV and TXT)
├── reports.py       # Expense summary calculations
├── expenses_log.csv # Generated expense records (created on use)
└── notes_log.txt    # Generated quick notes log (created on use)
