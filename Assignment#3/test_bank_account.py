import pytest

from bank_account import BankAccount


@pytest.fixture
def account():
    """Provide a fresh account with a known balance for each test."""
    return BankAccount(100.0)


def test_deposit_increases_balance(account):
    assert account.deposit(25.0) == 125.0
    assert account.balance == 125.0


def test_withdrawal_decreases_balance(account):
    assert account.withdraw(30.0) == 70.0
    assert account.balance == 70.0


def test_calculate_interest_returns_simple_interest(account):
    assert account.calculate_interest(5.0) == 5.0
    assert account.balance == 100.0


def test_withdraw_exact_balance_leaves_zero(account):
    assert account.withdraw(100.0) == 0.0
    assert account.balance == 0.0


def test_zero_percent_interest_returns_zero(account):
    assert account.calculate_interest(0.0) == 0.0


def test_negative_deposit_raises_value_error(account):
    with pytest.raises(ValueError, match="greater than zero"):
        account.deposit(-10.0)


def test_zero_deposit_raises_value_error(account):
    with pytest.raises(ValueError, match="greater than zero"):
        account.deposit(0.0)


def test_zero_withdrawal_raises_value_error(account):
    with pytest.raises(ValueError, match="greater than zero"):
        account.withdraw(0.0)


def test_withdrawal_over_balance_raises_value_error(account):
    with pytest.raises(ValueError, match="Insufficient funds"):
        account.withdraw(100.01)


def test_negative_interest_rate_raises_value_error(account):
    with pytest.raises(ValueError, match="cannot be negative"):
        account.calculate_interest(-1.0)
