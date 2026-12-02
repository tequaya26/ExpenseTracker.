"""Command-line interface for the Expense Tracker."""
from pathlib import Path
from datetime import date
from expense import Expense
from expense_manager import ExpenseManager
from file_handler import FileHandler
from filters import filter_expenses
from exporter import export_csv

DATA_FILE = Path("data/expenses.json")
EXPORT_FILE = Path("exports/expenses.csv")

def print_expenses(expenses):
    if not expenses:
        print("\nNo expenses found.")
        return
    print("\n{:<12} {:<16} {:<32} {:>12}".format("DATE", "CATEGORY", "DESCRIPTION", "AMOUNT"))
    print("-" * 76)
    for item in expenses:
        print("{:<12} {:<16} {:<32} {:>12.2f}".format(
            item.expense_date, item.category[:16], item.description[:32], item.amount))
    print("-" * 76)
    print(f"{'TOTAL':<62} {sum(x.amount for x in expenses):>12.2f}")

def prompt_date(label, optional=True):
    while True:
        value = input(label).strip()
        if not value and optional:
            return None
        try:
            date.fromisoformat(value)
            return value
        except ValueError:
            print("Enter a valid date in YYYY-MM-DD format.")

def add_expense(manager):
    print("\nAdd an expense")
    expense_date = prompt_date("Date (YYYY-MM-DD, blank for today): ")
    expense_date = expense_date or date.today().isoformat()
    category = input("Category: ").strip()
    description = input("Description: ").strip()
    try:
        amount = float(input("Amount: ").strip())
        manager.add_expense(Expense(expense_date, category, description, amount))
        print("Expense added.")
    except (ValueError, TypeError) as exc:
        print(f"Could not add expense: {exc}")

def filter_menu(manager):
    print("\nLeave a field blank to skip that filter.")
    try:
        start = prompt_date("Start date (YYYY-MM-DD): ")
        end = prompt_date("End date (YYYY-MM-DD): ")
        category = input("Category: ").strip() or None
        print_expenses(filter_expenses(manager.get_expenses(), start, end, category))
    except ValueError as exc:
        print(f"Filter error: {exc}")

def main():
    manager = ExpenseManager()
    if DATA_FILE.exists():
        try:
            manager.replace_expenses(FileHandler.load_json(DATA_FILE))
            print(f"Loaded {len(manager.expenses)} expense(s).")
        except (OSError, ValueError) as exc:
            print(f"Could not load default data file: {exc}")

    actions = {
        "1": ("Add expense", lambda: add_expense(manager)),
        "2": ("View all expenses", lambda: print_expenses(manager.get_expenses())),
        "3": ("Filter expenses", lambda: filter_menu(manager)),
        "4": ("Save expenses to JSON", lambda: save_data(manager)),
        "5": ("Open expenses from JSON", lambda: open_data(manager)),
        "6": ("Export expenses to CSV", lambda: export_data(manager)),
    }
    while True:
        print("\n========== EXPENSE TRACKER ==========")
        for key, (label, _) in actions.items():
            print(f"{key}. {label}")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Goodbye.")
            break
        action = actions.get(choice)
        if action:
            action[1]()
        else:
            print("Invalid option. Choose 0–6.")

def save_data(manager):
    try:
        FileHandler.save_json(manager.get_expenses(), DATA_FILE)
        print(f"Saved {len(manager.expenses)} expense(s) to {DATA_FILE}.")
    except OSError as exc:
        print(f"Save failed: {exc}")

def open_data(manager):
    filepath = input("JSON file path [data/expenses.json]: ").strip() or str(DATA_FILE)
    try:
        records = FileHandler.load_json(filepath)
        manager.replace_expenses(records)
        print(f"Opened {len(records)} expense(s) from {filepath}.")
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Could not open file: {exc}")

def export_data(manager):
    filepath = input("CSV file path [exports/expenses.csv]: ").strip() or str(EXPORT_FILE)
    try:
        export_csv(manager.get_expenses(), filepath)
        print(f"Exported {len(manager.expenses)} expense(s) to {filepath}.")
    except OSError as exc:
        print(f"Export failed: {exc}")

if __name__ == "__main__":
    import json
    main()
