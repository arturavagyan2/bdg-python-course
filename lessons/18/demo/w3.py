class BankAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("negative opening balance")
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            return False
        self.balance += amount
        return True

a = BankAccount("Mina", 100)
b = BankAccount("Sam", 20)
result = a.deposit(20)
print(result, a.balance, b.balance)
print(BankAccount.deposit(b, 5), b.balance)
print(a.deposit(0), a.balance)
