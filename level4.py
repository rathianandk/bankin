from typing import Optional, List


class BankingSystemLevel4:
    def __init__(self):
        self.accounts = {}  # { acc_id: {"balance": int, "outgoing": int} }
        self.account_history = {}  # { acc_id: [(ts, balance), ...] }
        self.payments = {}
        self.payment_counter = 0

    def _record_balance(self, account_id: str, timestamp: int):
        if account_id not in self.account_history:
            self.account_history[account_id] = []
        self.account_history[account_id].append((timestamp, self.accounts[account_id]["balance"]))

    def _process_pending_cashbacks(self, now_ts: int):
        for pid, pinfo in self.payments.items():
            if (not pinfo["cashback_processed"] and pinfo["cashback_time"] <= now_ts):
                acc = pinfo["account_id"]
                if acc in self.accounts:
                    cashback_amount = (pinfo["amount"] * 2) // 100
                    self.accounts[acc]["balance"] += cashback_amount
                    self._record_balance(acc, pinfo["cashback_time"])
                pinfo["cashback_processed"] = True

    def create_account(self, timestamp: int, account_id: str) -> bool:
        self._process_pending_cashbacks(timestamp)
        if account_id in self.accounts:
            return False
        self.accounts[account_id] = {"balance": 0, "outgoing": 0}
        self._record_balance(account_id, timestamp)
        return True

    def deposit(self, timestamp: int, account_id: str, amount: int) -> Optional[int]:
        self._process_pending_cashbacks(timestamp)
        if account_id not in self.accounts:
            return None
        self.accounts[account_id]["balance"] += amount
        self._record_balance(account_id, timestamp)
        return self.accounts[account_id]["balance"]

    def transfer(self, timestamp: int, source_account_id: str, target_account_id: str, amount: int) -> Optional[int]:
        self._process_pending_cashbacks(timestamp)
        if (source_account_id not in self.accounts
                or target_account_id not in self.accounts
                or source_account_id == target_account_id):
            return None
        if self.accounts[source_account_id]["balance"] < amount:
            return None
        self.accounts[source_account_id]["balance"] -= amount
        self.accounts[target_account_id]["balance"] += amount
        self.accounts[source_account_id]["outgoing"] += amount
        self._record_balance(source_account_id, timestamp)
        self._record_balance(target_account_id, timestamp)
        return self.accounts[target_account_id]["balance"]

    def pay(self, timestamp: int, account_id: str, amount: int) -> Optional[str]:
        self._process_pending_cashbacks(timestamp)
        if account_id not in self.accounts:
            return None
        if self.accounts[account_id]["balance"] < amount:
            return None
        self.accounts[account_id]["balance"] -= amount
        self.accounts[account_id]["outgoing"] += amount
        self.payment_counter += 1
        pid = f"payment{self.payment_counter}"
        self.payments[pid] = {
            "account_id": account_id,
            "amount": amount,
            "timestamp": timestamp,
            "cashback_time": timestamp + 86400000,
            "cashback_processed": False
        }
        self._record_balance(account_id, timestamp)
        return pid

    def get_payment_status(self, timestamp: int, account_id: str, payment: str) -> Optional[str]:
        self._process_pending_cashbacks(timestamp)
        if account_id not in self.accounts:
            return None
        if payment not in self.payments:
            return None
        pinfo = self.payments[payment]
        if pinfo["account_id"] != account_id:
            return None
        return "CASHBACK_RECEIVED" if pinfo["cashback_processed"] else "IN_PROGRESS"

    def top_spenders(self, timestamp: int, n: int) -> List[str]:
        self._process_pending_cashbacks(timestamp)
        sorted_accs = sorted(self.accounts.items(), key=lambda x: (-x[1]["outgoing"], x[0]))
        top_n = sorted_accs[:n]
        return [f"{acc_id}({acc_data['outgoing']})" for acc_id, acc_data in top_n]

    def merge_accounts(self, timestamp: int, account_id_1: str, account_id_2: str) -> bool:
        self._process_pending_cashbacks(timestamp)
        if (account_id_1 == account_id_2 or account_id_1 not in self.accounts or account_id_2 not in self.accounts):
            return False
        # move balances and outgoing
        self.accounts[account_id_1]["balance"] += self.accounts[account_id_2]["balance"]
        self.accounts[account_id_1]["outgoing"] += self.accounts[account_id_2]["outgoing"]
        # reassign payments that belonged to account_id_2
        for pid, pinfo in self.payments.items():
            if pinfo["account_id"] == account_id_2:
                pinfo["account_id"] = account_id_1
        # merge histories
        if account_id_2 in self.account_history:
            if account_id_1 not in self.account_history:
                self.account_history[account_id_1] = []
            self.account_history[account_id_1].extend(self.account_history[account_id_2])
            self.account_history[account_id_1].sort(key=lambda x: x[0])
        # remove account2
        del self.accounts[account_id_2]
        if account_id_2 in self.account_history:
            del self.account_history[account_id_2]
        self._record_balance(account_id_1, timestamp)
        return True

    def get_balance(self, timestamp: int, account_id: str, time_at: int) -> Optional[int]:
        self._process_pending_cashbacks(timestamp)
        if account_id not in self.account_history:
            return None
        hist = self.account_history[account_id]
        res = None
        for ts, bal in hist:
            if ts <= time_at:
                res = bal
            else:
                break
        return res
