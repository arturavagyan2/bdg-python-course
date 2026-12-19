class BrokenAccount:
    def deposit(self, amount):
        return amount

print(BrokenAccount().deposit(20))
