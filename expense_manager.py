"""In-memory expense collection and operations."""
from expense import Expense

class ExpenseManager:
    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        if not isinstance(expense, Expense):
            raise TypeError("Expected an Expense object.")
        self.expenses.append(expense)

    def replace_expenses(self, expenses):
        self.expenses = list(expenses)

    def get_expenses(self):
        return sorted(self.expenses, key=lambda item: item.expense_date)

    def total(self, expenses=None):
        records = self.expenses if expenses is None else expenses
        return sum(item.amount for item in records)
