import pytest
from level1 import BankingSystemLevel1


def test_create_and_deposit_and_transfer():
    b = BankingSystemLevel1()
    assert b.create_account(1, "a1") is True
    # duplicate
    assert b.create_account(2, "a1") is False
    assert b.create_account(3, "a2") is True

    # deposit
    assert b.deposit(4, "a1", 1000) == 1000
    assert b.deposit(5, "nope", 10) is None

    # transfer insufficient
    assert b.transfer(6, "a1", "a2", 2000) is None
    # valid transfer
    assert b.transfer(7, "a1", "a2", 200) == 1200  # target balance becomes 1200
    # balances updated accordingly
    assert b.accounts["a1"]["balance"] == 800
    assert b.accounts["a2"]["balance"] == 1200


def test_transfer_invalid_accounts():
    b = BankingSystemLevel1()
    assert b.transfer(1, "x", "y", 10) is None
    assert b.create_account(2, "x")
    assert b.transfer(3, "x", "x", 5) is None
