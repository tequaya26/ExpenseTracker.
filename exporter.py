"""CSV export functionality."""
import csv
from pathlib import Path

FIELDS = ["expense_date", "category", "description", "amount"]

def export_csv(expenses, filepath):
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        for expense in expenses:
            writer.writerow(expense.to_dict())
    return path
