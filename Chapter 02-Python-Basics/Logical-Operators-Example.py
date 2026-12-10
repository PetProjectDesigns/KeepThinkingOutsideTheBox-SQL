# AND: Both sides must be True for the whole thing to be True
result_and = (5 > 3 and 8 > 6)  # True and True -> True
print(f"5 > 3 and 8 > 6: {result_and}")

# OR: At least one side must be True for the whole thing to be True
result_or = (5 > 3 or 8 < 6)    # True or False -> True
print(f"5 > 3 or 8 < 6: {result_or}")

# NOT: Flips the result (True becomes False, False becomes True)
result_not = not(5 > 3)         # not(True) -> False
print(f"not(5 > 3): {result_not}")