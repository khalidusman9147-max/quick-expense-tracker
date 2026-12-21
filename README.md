# Quick Expense Tracker

A lightweight command-line expense tracker built with Python's standard library. It saves entries locally to a JSON file and summarizes spending by category.

## Features
- Add expenses with an amount, category, and short note
- List all saved expenses with timestamps
- View total spending grouped by category

## Requirements
- Python 3.8 or newer (no third-party packages required)

## Usage
```bash
python expense_tracker.py add 450 food "Lunch"
python expense_tracker.py list
python expense_tracker.py summary
```

## Data Storage
Entries are stored in `expenses.json` in the same folder where you run the script.
