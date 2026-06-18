import pytest
from level3 import BankingSystemLevel3


DAY = 86400000


def test_pay_and_cashback_lifecycle():
    b = BankingSystemLevel3()
    b.create_account(1, "u1")
    b.create_account(2, "u2")
    b.deposit(3, "u1", 2000)

    pid = b.pay(4, "u1", 1000)
    assert isinstance(pid, str) and pid.startswith("payment")
    # subsequent pay that would exceed balance should return None
    assert b.pay(5, "u1", 1500) is None

    # invalid queries
    assert b.get_payment_status(6, "noexist", pid) is None
    assert b.get_payment_status(6, "u1", "payment999") is None
    assert b.get_payment_status(6, "u2", pid) is None

    # in progress before cashback time
    assert b.get_payment_status(6, "u1", pid) == "IN_PROGRESS"

    # after cashback time
    assert b.get_payment_status(4 + DAY + 1, "u1", pid) == "CASHBACK_RECEIVED"

    # top spenders should reflect outgoing (1000)
    assert b.top_spenders(4 + DAY + 2, 2) == ["u1(1000)", "u2(0)"]


def test_deposit_triggers_cashback_processing():
    b = BankingSystemLevel3()
    b.create_account(1, "a")
    b.deposit(2, "a", 1000)
    pid = b.pay(3, "a", 100)
    # at timestamp before cashback, cashback not applied
    assert b.get_payment_status(3 + DAY - 1, "a", pid) == "IN_PROGRESS"
    # deposit at time >= cashback will process cashback
    b.deposit(3 + DAY, "a", 10)
    assert b.get_payment_status(3 + DAY, "a", pid) == "CASHBACK_RECEIVED"
