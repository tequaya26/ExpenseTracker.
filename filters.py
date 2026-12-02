"""Expense filtering helpers."""
from datetime import date

def filter_expenses(expenses, start_date=None, end_date=None, category=None):
    start = date.fromisoformat(start_date) if start_date else None
    end = date.fromisoformat(end_date) if end_date else None
    if start and end and start > end:
        raise ValueError("Start date cannot be later than end date.")

    selected = []
    for expense in expenses:
        expense_day = date.fromisoformat(expense.expense_date)
        if start and expense_day < start:
            continue
        if end and expense_day > end:
            continue
        if category and expense.category.casefold() != category.casefold():
            continue
        selected.append(expense)
    return selected
