def split_expenses(expenses):
    total = sum(expenses.values())
    n = len(expenses)
    share = total / n
    return {friend: round(share - amount, 2) for friend, amount in expenses.items()}