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

a = BankAccount("Mina", 100)
print(a)
text = str(a)
print(text)
a.deposit(5)
print(a)
print(a.balance + 1)
print(a.history)
