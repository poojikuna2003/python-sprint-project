class Account:
    def __init__(self, account_id: str, name: str, initial_balance: float = 0):
        self.id = account_id
        self.name = name
        self.balance = initial_balance
        self.transactions = [f"Account created with balance {initial_balance}"]

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than 0.")
        self.balance += amount
        self.transactions.append(f"Deposited {amount}")
        return self.balance

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than 0.")
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount
        self.transactions.append(f"Withdrew {amount}")
        return self.balance

    def get_balance(self):
        return self.balance

    def get_history(self):
        return self.transactions

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "balance": self.balance,
            "transactions": self.transactions,
        }

    @classmethod
    def from_dict(cls, data: dict):
        account = cls(data["id"], data["name"], data["balance"])
        account.transactions = data.get("transactions", [])
        return account
