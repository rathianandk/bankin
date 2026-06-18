from typing import Optional, List


class BankingSystemLevel2:
    def __init__(self):
        self.accounts = {}  # { account_id: {"balance": int, "outgoing": int} }

    def create_account(self, timestamp: int, account_id: str) -> bool:
        if account_id in self.accounts:
            return False
        self.accounts[account_id] = {"balance": 0, "outgoing": 0}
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
        self.accounts[source_account_id]["outgoing"] += amount
        return self.accounts[target_account_id]["balance"]

    def top_spenders(self, timestamp: int, n: int) -> List[str]:
        sorted_accs = sorted(self.accounts.items(), key=lambda x: (-x[1]["outgoing"], x[0]))
        top_n = sorted_accs[:n]
        return [f"{acc_id}({acc_data['outgoing']})" for acc_id, acc_data in top_n]
