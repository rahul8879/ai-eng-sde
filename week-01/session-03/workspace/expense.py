def split_bill(total, people):
    """Split the total expense equally among the number of people."""
    if people <= 0:
        raise ValueError("Number of people must be greater than zero.")
    if total < 0:
        raise ValueError("Total expense must not be negative.")
    share = total / people
    return [share] * people


def split_unequally(total, percentages):
    """Split the total expense according to the percentage shares."""
    if total < 0:
        raise ValueError("Total expense must not be negative.")
    if not percentages or sum(percentages) != 100:
        raise ValueError("Percentages must sum to 100.")
    if any(p < 0 for p in percentages):
        raise ValueError("Percentages must not be negative.")

    shares = [(total * p) / 100 for p in percentages]
    return shares
