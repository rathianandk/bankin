import pytest
from level2 import BankingSystemLevel2


def test_top_spenders_ordering_and_transfer():
    b = BankingSystemLevel2()
    b.create_account(1, "c")
    b.create_account(2, "b")
    b.create_account(3, "a")

    b.deposit(4, "a", 2000)
    b.deposit(5, "b", 3000)
    b.deposit(6, "c", 4000)

    # c transfers 500 to b
    assert b.transfer(7, "c", "b", 500) == 3500
    # top spenders: c(500), a(0), b(0) - alphabetical tie-break
    assert b.top_spenders(8, 3) == ["c(500)", "a(0)", "b(0)"]

    # c transfers to a
    assert b.transfer(9, "c", "a", 500) == 2500
    # now a and c both outgoing 500, tie by name
    assert b.top_spenders(10, 3) == ["a(500)", "c(500)", "b(0)"]


def test_transfer_errors():
    b = BankingSystemLevel2()
    b.create_account(1, "x")
    b.create_account(2, "y")
    assert b.transfer(3, "x", "y", 10) is None  # insufficient
    assert b.transfer(4, "x", "z", 1) is None  # target missing
