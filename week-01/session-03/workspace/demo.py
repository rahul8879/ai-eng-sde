from expense import split_bill, split_unequally

# Demo of equal split
print("Equal split of $120 among 4 people:")
equal_split = split_bill(120, 4)
print(equal_split)

# Demo of unequal split
print("\nUnequal split of $150 among 3 people with percentages 40%, 35%, 25%:")
unequal_split = split_unequally(150, [40, 35, 25])
print(unequal_split)
