from collections import defaultdict
from datetime import datetime
import json
from pathlib import Path
import sys

DATA_FILE = Path("expenses.json")


def load_expenses() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def save_expenses(expenses: list[dict]) -> None:
    DATA_FILE.write_text(json.dumps(expenses, indent=2), encoding="utf-8")


def add_expense(amount_text: str, category: str, note: str) -> None:
    amount = float(amount_text)
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    expenses = load_expenses()
    expenses.append(
        {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "category": category.strip().lower(),
            "amount": round(amount, 2),
            "note": note.strip(),
        }
    )
    save_expenses(expenses)
    print(f"Saved: {amount:.2f} under '{category.strip().lower()}'")


def list_expenses() -> None:
    expenses = load_expenses()
    if not expenses:
        print("No expenses recorded yet.")
        return
    for index, item in enumerate(expenses, start=1):
        note = f" - {item['note']}" if item["note"] else ""
        print(f"{index}. [{item['date']}] {item['category']}: {item['amount']:.2f}{note}")


def show_summary() -> None:
    expenses = load_expenses()
    if not expenses:
        print("No expenses recorded yet.")
        return
    totals: dict[str, float] = defaultdict(float)
    for item in expenses:
        totals[item["category"]] += item["amount"]
    grand_total = sum(totals.values())
    for category, total in sorted(totals.items()):
        print(f"{category}: {total:.2f}")
    print(f"Total: {grand_total:.2f}")


def main() -> None:
    if len(sys.argv) < 2:
        print("Commands: add <amount> <category> [note] | list | summary")
        return

    command = sys.argv[1].lower()
    if command == "add" and len(sys.argv) >= 4:
        note = " ".join(sys.argv[4:]) if len(sys.argv) > 4 else ""
        add_expense(sys.argv[2], sys.argv[3], note)
    elif command == "list":
        list_expenses()
    elif command == "summary":
        show_summary()
    else:
        print("Commands: add <amount> <category> [note] | list | summary")


if __name__ == "__main__":
    main()
