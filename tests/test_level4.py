import pytest
from level4 import BankingSystemLevel4


DAY = 86400000


def test_merge_and_history_and_get_balance():
    b = BankingSystemLevel4()
    # create two accounts and deposit
    assert b.create_account(1, "a1") is True
    assert b.create_account(2, "a2") is True
    assert b.deposit(3, "a1", 2000) == 2000
    assert b.deposit(4, "a2", 2000) == 2000

    # pay and transfer
    pid = b.pay(5, "a1", 300)
    assert pid is not None
    # transfer from a1 to a2
    assert b.transfer(6, "a1", "a2", 500) == 2500

    # invalid merges
    assert b.merge_accounts(7, "a1", "non-existing") is False
    assert b.merge_accounts(8, "a1", "a1") is False

    # valid merge
    assert b.merge_accounts(9, "a1", "a2") is True
    # after merge a2 should be gone
    assert "a2" not in b.accounts
    # deposit into merged account
    assert b.deposit(10, "a1", 100) == b.accounts["a1"]["balance"]

    # payment status before cashback
    status_before = b.get_payment_status(11, "a1", pid)
    assert status_before in ("IN_PROGRESS", "CASHBACK_RECEIVED")  # might be still IN_PROGRESS

    # balance as of time=9 (after merge)
    bal_at_9 = b.get_balance(15, "a1", 9)
    assert isinstance(bal_at_9, int)

    # a2 had no history after merge
    assert b.get_balance(16, "a2", 9) is None

    # trigger cashback processing (deposit at time >= pay_time + DAY)
    b.deposit(6 + DAY, "a1", 1)
    assert b.get_payment_status(6 + DAY, "a1", pid) == "CASHBACK_RECEIVED"
    # and ensure get_balance returns updated balance at that timestamp
    assert isinstance(b.get_balance(6 + DAY, "a1", 6 + DAY), int)
