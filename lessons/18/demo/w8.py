class BankAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("negative opening balance")
        self.owner = owner
        self.balance = balance
        self.history = []

    def get_balance(self):
        return self.balance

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

    def transfer_to(self, other, amount):
        if other is self or amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        other.balance += amount
        self.history.append(("sent", amount))
        other.history.append(("received", amount))
        return True

    def __str__(self):
        return f"{self.owner}: {self.balance} units"

sender = BankAccount("Mina", 100)
receiver = BankAccount("Sam", 20)
print(sender.transfer_to(receiver, 30))
print(sender)
print(receiver)
print(sender.history, receiver.history)
print(sender.transfer_to(sender, 1))
print(sender.balance, receiver.balance)
assert sender.balance + receiver.balance == 120
