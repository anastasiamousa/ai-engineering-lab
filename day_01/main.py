
from typing import TypedDict


class Transaction(TypedDict):
    name: str
    amount: int
    category: str



transactions: list[Transaction] = [
    {"name": "Salary", "amount": 4500, "category": "income"},
    {"name": "Rent", "amount": -1500, "category": "housing"},
    {"name": "Migros", "amount": -85, "category": "groceries"},
    {"name": "SBB", "amount": -120, "category": "transport"},
    {"name": "Coop", "amount": -45, "category": "groceries"},
    {"name": "Netflix", "amount": -20, "category": "entertainment"},
]


def calculate_balance(transactions: list[Transaction]) -> int:
    """Calculate the total balance."""
    return sum(transaction["amount"] for transaction in transactions)


def calculate_income(transactions: list[Transaction]) -> int:
    """Calculate the total income."""
    return sum(
        transaction["amount"]
        for transaction in transactions
        if transaction["amount"] > 0
    )


def calculate_expenses(transactions: list[Transaction]) -> int:
    """Calculate total expenses as a positive amount."""
    return abs(
        sum(
            transaction["amount"]
            for transaction in transactions
            if transaction["amount"] < 0
        )
    )


def get_transactions_by_category(transactions: list[Transaction], category: str) -> list[Transaction]:
    """Return transactions matching the given category."""
    return [
        transaction
        for transaction in transactions
        if transaction["category"] == category
    ]


def get_expenses_by_category(transactions: list[Transaction]) -> dict[str, int]:
    """Group expenses by category."""
    expenses: dict[str, int] = {}

    for transaction in transactions:
        if transaction["amount"] < 0:
            category = transaction["category"]
            expenses[category] = (
                expenses.get(category, 0)
                + abs(transaction["amount"])
            )
    return expenses


def main() -> None:
    print("Financial Summary")
    print("-------------------------")

    print(f"Balance: CHF {calculate_balance(transactions)}")
    print(f"Income: CHF {calculate_income(transactions)}")
    print(f"Expenses: CHF {calculate_expenses(transactions)}")

    print("\nGrocery transactions:")
    print(get_transactions_by_category(transactions, "groceries"))

    print("\nExpenses by category:")

    for category, amount in get_expenses_by_category(transactions).items():
        print(f"{category.title()}: CHF {amount}")


if __name__ == "__main__":
    main()
