"""Business logic for a simple bank account."""

import math


class BankAccount:
    """Track an account balance and calculate simple interest."""

    def __init__(self, initial_balance: float = 0.0) -> None:
        self._validate_finite_number(initial_balance, "Initial balance")
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self._balance = float(initial_balance)

    @property
    def balance(self) -> float:
        """Return the current account balance."""
        return self._balance

    def deposit(self, amount: float) -> float:
        """Add a positive amount to the balance and return the new balance."""
        self._validate_positive_amount(amount)
        self._balance += amount
        return self._balance

    def withdraw(self, amount: float) -> float:
        """Subtract a positive amount and return the new balance."""
        self._validate_positive_amount(amount)
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        return self._balance

    def calculate_interest(self, rate: float) -> float:
        """Return simple interest for a non-negative percentage rate."""
        self._validate_finite_number(rate, "Interest rate")
        if rate < 0:
            raise ValueError("Interest rate cannot be negative")
        return self._balance * rate / 100

    @staticmethod
    def _validate_positive_amount(amount: float) -> None:
        BankAccount._validate_finite_number(amount, "Amount")
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")

    @staticmethod
    def _validate_finite_number(value: float, label: str) -> None:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{label} must be a finite number")
        if not math.isfinite(value):
            raise ValueError(f"{label} must be a finite number")
