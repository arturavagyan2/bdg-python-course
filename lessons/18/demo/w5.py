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
alias = a
b = BankAccount("Mina", 100)
alias.deposit(5)
print(a.balance, alias.balance, b.balance)
print(alias is a, b is a)
