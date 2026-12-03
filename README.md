
# Python Expense Tracker

**Developer:** Te'Quaya Giddens

## Project Description

The Python Expense Tracker is a multi-module command-line application developed to help users record, manage, organize, and track personal expenses. It allows users to add expenses, view records, calculate totals, filter transactions, save data in JSON format, and export records to CSV.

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

## How to Run the Application

Open a terminal in the project folder and run:

```bash
python main.py
```

The application loads `data/expenses.json` automatically when it exists. Use menu option 4 to save changes.

## JSON Format

Expense files contain a JSON list. Each item has `expense_date` (YYYY-MM-DD), `category`, `description`, and `amount`.

## CSV Export

Choose menu option 6. The default output is `exports/expenses.csv`, which can be opened in Microsoft Excel.

## Project Modules

- `main.py`: command-line menu and user interaction
- `expense.py`: expense model and validation
- `expense_manager.py`: in-memory expense operations
- `file_handler.py`: JSON loading and saving
- `filters.py`: date and category filtering
- `exporter.py`: CSV export

## Development History

The project was developed in stages, with each Git commit representing a specific implementation step. The development history documents the progression from the initial project setup through the implementation of the expense model, expense management, JSON storage, filtering, CSV exporting, and automated testing.

## Developer

**Te'Quaya Giddens**

## Running Automated Tests

To run the automated tests, open a terminal in the project folder and execute:

```bash
python -m unittest discover -s tests -v
```

The tests check expense creation, input validation, expense management, filtering, JSON storage, and CSV exporting.
