"""JSON persistence for expense records."""
import json
from pathlib import Path
from expense import Expense

class FileHandler:
    @staticmethod
    def save_json(expenses, filepath):
        path = Path(filepath)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as file:
            json.dump([item.to_dict() for item in expenses], file, indent=4)
        return path

    @staticmethod
    def load_json(filepath):
        path = Path(filepath)
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            raise ValueError("The JSON file must contain a list of expenses.")
        try:
            return [Expense.from_dict(item) for item in data]
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"Invalid expense data in JSON file: {exc}") from exc
