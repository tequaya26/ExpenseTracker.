import csv
import json
import tempfile
import unittest
from pathlib import Path
from expense import Expense
from expense_manager import ExpenseManager
from file_handler import FileHandler
from filters import filter_expenses
from exporter import export_csv

class ExpenseTrackerTests(unittest.TestCase):
    def setUp(self):
        self.records = [
            Expense("2026-01-05", "Food", "Groceries", 25.50),
            Expense("2026-01-10", "Travel", "Bus fare", 3.00),
            Expense("2026-02-01", "Food", "Lunch", 8.75),
        ]

    def test_rejects_invalid_date_and_amount(self):
        with self.assertRaises(ValueError):
            Expense("05-01-2026", "Food", "Groceries", 10)
        with self.assertRaises(ValueError):
            Expense("2026-01-05", "Food", "Groceries", -1)

    def test_manager_add_and_total(self):
        manager = ExpenseManager()
        for record in self.records:
            manager.add_expense(record)
        self.assertEqual(manager.total(), 37.25)

    def test_filter_by_date_and_category(self):
        result = filter_expenses(self.records, "2026-01-01", "2026-01-31", "food")
        self.assertEqual([x.description for x in result], ["Groceries"])

    def test_json_round_trip(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "expenses.json"
            FileHandler.save_json(self.records, path)
            loaded = FileHandler.load_json(path)
            self.assertEqual([x.to_dict() for x in loaded], [x.to_dict() for x in self.records])

    def test_csv_export(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "expenses.csv"
            export_csv(self.records, path)
            with path.open(encoding="utf-8-sig", newline="") as file:
                rows = list(csv.DictReader(file))
            self.assertEqual(len(rows), 3)
            self.assertEqual(rows[0]["category"], "Food")

if __name__ == "__main__":
    unittest.main()
