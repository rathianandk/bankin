from typing import Optional, List


class BankingSystemLevel3:
    def __init__(self):
        self.accounts = {}  # { acc_id: {"balance": int, "outgoing": int} }
        self.payments = {}  # { "paymentX": {"account_id": str, "amount": int, "timestamp": int, "cashback_time": int, "cashback_processed": bool } }
        self.payment_counter = 0

    def _process_pending_cashbacks(self, now_ts: int):
        for payment_id, pinfo in self.payments.items():
            if (not pinfo["cashback_processed"] and pinfo["cashback_time"] <= now_ts):
                acc = pinfo["account_id"]
                if acc in self.accounts:
                    cashback_amount = (pinfo["amount"] * 2) // 100
                    self.accounts[acc]["balance"] += cashback_amount
                pinfo["cashback_processed"] = True

    def create_account(self, timestamp: int, account_id: str) -> bool:
        self._process_pending_cashbacks(timestamp)
        if account_id in self.accounts:
            return False
        self.accounts[account_id] = {"balance": 0, "outgoing": 0}
        return True

    def deposit(self, timestamp: int, account_id: str, amount: int) -> Optional[int]:
        self._process_pending_cashbacks(timestamp)
        if account_id not in self.accounts:
            return None
        self.accounts[account_id]["balance"] += amount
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
            "cashback_time": timestamp + 86400000,  # 1 day in same units used by caller
            "cashback_processed": False
        }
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
