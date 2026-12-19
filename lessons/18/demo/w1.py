def deposit(account, amount):
    if amount <= 0:
        return False
    account["balance"] += amount
    return True

mina = {"owner": "Mina", "balance": 100}
sam = {"owner": "Sam", "balance": 20}
print(deposit(mina, 20))
print(mina["balance"], sam["balance"])
