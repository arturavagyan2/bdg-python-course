class SharedAccount:
    history = []  # Deliberate shared-state mistake.

first = SharedAccount()
second = SharedAccount()
first.history.append(("deposit", 5))
print(second.history)

class BankAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("negative opening balance")
        self.owner = owner
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            return False
        self.balance += amount
        self.history.append(("deposit", amount))
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        self.history.append(("withdraw", amount))
        return True

    def get_balance(self):
        return self.balance

    def __str__(self):
        return f"{self.owner}: {self.balance} units"

first = BankAccount("Mina", 100)
second = BankAccount("Sam", 20)
first.deposit(5)
first.deposit(0)
print(first.history)
print(second.history)
print(first.history is second.history)
