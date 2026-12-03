
"""Automated tests for the Expense Tracker."""

import csv
import tempfile
import unittest
from pathlib import Path

from expense import Expense
from expense_manager import ExpenseManager
from exporter import export_csv
from file_handler import FileHandler
from filters import filter_expenses


class ExpenseTests(unittest.TestCase):

    def test_create_expense(self):
        expense = Expense("2026-12-01", "Food", "Lunch", 10)
        self.assertEqual(expense.amount, 10)

    def test_reject_negative_amount(self):
        with self.assertRaises(ValueError):
            Expense("2026-12-01", "Food", "Lunch", -5)

    def test_reject_invalid_date(self):
        with self.assertRaises(ValueError):
            Expense("invalid-date", "Food", "Lunch", 10)

    def test_rejects_invalid_date_and_amount(self):
        with self.assertRaises(ValueError):
            Expense("05-01-2026", "Food", "Groceries", 10)
        with self.assertRaises(ValueError):
            Expense("2026-01-05", "Food", "Groceries", -1)


class ManagerTests(unittest.TestCase):

    def test_add_expense_and_calculate_total(self):
        manager = ExpenseManager()
        manager.add_expense(Expense("2026-12-01", "Food", "Lunch", 10))
        manager.add_expense(Expense("2026-12-02", "Travel", "Bus", 5))

        self.assertEqual(len(manager.get_expenses()), 2)
        self.assertEqual(manager.total(), 15)

    def test_manager_add_and_total(self):
        manager = ExpenseManager()
        records = [
            Expense("2026-01-05", "Food", "Groceries", 25.50),
            Expense("2026-01-10", "Travel", "Bus fare", 3.00),
            Expense("2026-02-01", "Food", "Lunch", 8.75),
        ]

        for record in records:
            manager.add_expense(record)

        self.assertEqual(manager.total(), 37.25)


class StorageAndFilterTests(unittest.TestCase):

    def setUp(self):
        self.expenses = [
            Expense("2026-12-01", "Food", "Lunch", 10),
            Expense("2026-12-02", "Travel", "Bus", 5),
        ]
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_json_save_and_load(self):
        path = self.folder / "expenses.json"
        FileHandler.save_json(self.expenses, path)
        loaded = FileHandler.load_json(path)

        self.assertEqual(len(loaded), 2)

    def test_json_round_trip(self):
        records = [
            Expense("2026-01-05", "Food", "Groceries", 25.50),
            Expense("2026-01-10", "Travel", "Bus fare", 3.00),
        ]

        path = self.folder / "round_trip.json"
        FileHandler.save_json(records, path)
        loaded = FileHandler.load_json(path)

        self.assertEqual(
            [x.to_dict() for x in loaded],
            [x.to_dict() for x in records]
        )

    def test_filter_by_category(self):
        result = filter_expenses(self.expenses, category="food")
        self.assertEqual(len(result), 1)

    def test_filter_by_date(self):
        result = filter_expenses(
            self.expenses,
            start_date="2026-12-02",
            end_date="2026-12-02"
        )
        self.assertEqual(len(result), 1)

    def test_filter_by_date_and_category(self):
        records = [
            Expense("2026-01-05", "Food", "Groceries", 25.50),
            Expense("2026-01-10", "Travel", "Bus fare", 3.00),
            Expense("2026-02-01", "Food", "Lunch", 8.75),
        ]

        result = filter_expenses(
            records, "2026-01-01", "2026-01-31", "food"
        )

        self.assertEqual(
            [x.description for x in result],
            ["Groceries"]
        )

    def test_export_to_csv(self):
        path = self.folder / "expenses.csv"
        export_csv(self.expenses, path)

        with path.open(encoding="utf-8-sig", newline="") as file:
            rows = list(csv.DictReader(file))

        self.assertEqual(len(rows), 2)

    def test_csv_export(self):
        path = self.folder / "three_expenses.csv"
        records = [
            Expense("2026-01-05", "Food", "Groceries", 25.50),
            Expense("2026-01-10", "Travel", "Bus fare", 3.00),
            Expense("2026-02-01", "Food", "Lunch", 8.75),
        ]

        export_csv(records, path)

        with path.open(encoding="utf-8-sig", newline="") as file:
            rows = list(csv.DictReader(file))

        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0]["category"], "Food")


if __name__ == "__main__":
    unittest.main()
