# Python Expense Tracker

A multi-module command-line application for recording, viewing, filtering, saving, opening, and exporting personal expenses.

## Features
- Add expenses with a date, category, description, and positive amount.
- View expenses and calculate totals.
- Filter by start date, end date, category, or a combination.
- Save records to JSON and open existing JSON expense files.
- Export records to CSV (UTF-8 with BOM) for Microsoft Excel.
- Input validation and clear error messages.

## Requirements
- Python 3.9 or newer
- No third-party packages are required.

## Run the application
Open a terminal in the project folder and run:

```bash
python main.py
```

The application loads `data/expenses.json` automatically when it exists. Use menu option 4 to save changes.

## JSON format
Expense files contain a JSON list. Each item has `expense_date` (YYYY-MM-DD), `category`, `description`, and `amount`.

## CSV export
Choose menu option 6. The default output is `exports/expenses.csv`, which can be opened in Microsoft Excel.

## Project modules
- `main.py`: command-line menu and user interaction
- `expense.py`: expense model and validation
- `expense_manager.py`: in-memory expense operations
- `file_handler.py`: JSON loading and saving
- `filters.py`: date and category filtering
- `exporter.py`: CSV export

## Development history
The Git repository contains staged development commits for the project. Each commit represents a focused implementation step.
