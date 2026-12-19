class BankAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("negative opening balance")
        self.owner = owner
        self.balance = balance

print("class defined")
a = BankAccount("Mina", 100)
b = BankAccount("Sam", 20)
a.balance = 120
print(a.owner, a.balance)
print(b.owner, b.balance)
print(a is b)
