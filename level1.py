from typing import Optional


class BankingSystemLevel1:
    def __init__(self):
        self.accounts = {}  # { account_id: {"balance": int} }

    def create_account(self, timestamp: int, account_id: str) -> bool:
        if account_id in self.accounts:
            return False
        self.accounts[account_id] = {"balance": 0}
        return True

    def deposit(self, timestamp: int, account_id: str, amount: int) -> Optional[int]:
        if account_id not in self.accounts:
            return None
        self.accounts[account_id]["balance"] += amount
        return self.accounts[account_id]["balance"]

    def transfer(self, timestamp: int, source_account_id: str, target_account_id: str, amount: int) -> Optional[int]:
        if (source_account_id not in self.accounts
                or target_account_id not in self.accounts
                or source_account_id == target_account_id):
            return None
        if self.accounts[source_account_id]["balance"] < amount:
            return None
        self.accounts[source_account_id]["balance"] -= amount
        self.accounts[target_account_id]["balance"] += amount
        return self.accounts[target_account_id]["balance"]
