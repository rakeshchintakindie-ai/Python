transactions = [
    ("101", "DEPOSIT", 10000),
    ("102", "DEPOSIT", 15000),
    ("101", "WITHDRAWAL", 3000),
    ("102", "WITHDRAWAL", 5000),
    ("101", "DEPOSIT", 2000)
]

result = {}

for customer, txn_type, amount in transactions:

    if customer not in result:
        result[customer] = 0

    if txn_type == "DEPOSIT":
        result[customer] += amount

    elif txn_type == "WITHDRAWAL":
        result[customer] -= amount

print(result)
