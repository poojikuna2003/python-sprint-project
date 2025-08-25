import json
from account import Account

class Bank:
    def __init__(self):
        self.accounts = []
        self.load_from_file()

    def create_account(self, account_id: str, name: str, initial_balance: float = 0):
        if self.find_account_by_id(account_id):
            raise ValueError(f"Account with ID {account_id} already exists.")
        account = Account(account_id, name, initial_balance)
        self.accounts.append(account)
        self.save_to_file()
        return account

    def find_account_by_id(self, account_id: str):
        for acc in self.accounts:
            if acc.id == account_id:
                return acc
        return None

    def deposit_to_account(self, account_id: str, amount: float):
        acc = self.find_account_by_id(account_id)
        if not acc:
            raise ValueError(f"Account with ID {account_id} not found.")
        acc.deposit(amount)
        self.save_to_file()
        return acc.balance

    def withdraw_from_account(self, account_id: str, amount: float):
        acc = self.find_account_by_id(account_id)
        if not acc:
            raise ValueError(f"Account with ID {account_id} not found.")
        acc.withdraw(amount)
        self.save_to_file()
        return acc.balance

    def show_account_details(self, account_id: str):
        acc = self.find_account_by_id(account_id)
        if not acc:
            raise ValueError(f"Account with ID {account_id} not found.")
        return {
            "id": acc.id,
            "name": acc.name,
            "balance": acc.get_balance(),
            "transactions": acc.get_history(),
        }

    def save_to_file(self, filename="bank.json"):
        data = [acc.to_dict() for acc in self.accounts]
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)

    def load_from_file(self, filename="bank.json"):
        try:
            with open(filename, "r") as f:
                data = json.load(f)
                self.accounts = [Account.from_dict(acc_data) for acc_data in data]
        except FileNotFoundError:
            self.accounts = []
