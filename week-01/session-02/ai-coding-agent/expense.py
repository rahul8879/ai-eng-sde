def split_bill(total, people):
    """Divide the total expense equally among all people."""
    if people == 0:
        return 0
    return total / people
