"""Expense model and validation."""
from dataclasses import dataclass, asdict
from datetime import date
from decimal import Decimal, InvalidOperation

@dataclass
class Expense:
    expense_date: str
    category: str
    description: str
    amount: float

    def __post_init__(self):
        try:
            date.fromisoformat(self.expense_date)
        except (TypeError, ValueError):
            raise ValueError("Date must use YYYY-MM-DD format.")
        if not self.category.strip():
            raise ValueError("Category cannot be empty.")
        if not self.description.strip():
            raise ValueError("Description cannot be empty.")
        try:
            amount = Decimal(str(self.amount))
        except (InvalidOperation, TypeError):
            raise ValueError("Amount must be a valid number.")
        if not amount.is_finite() or amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        self.amount = float(amount.quantize(Decimal("0.01")))

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data):
        return cls(
            expense_date=data["expense_date"],
            category=data["category"],
            description=data["description"],
            amount=data["amount"],
        )
