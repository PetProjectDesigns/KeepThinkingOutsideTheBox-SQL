# Creating another set
more_fruits = {"banana", "kiwi", "grape"}

# Set operations
# Union of two sets
union_set = fruits.union(more_fruits)

# Intersection of two sets
intersection_set = fruits.intersection(more_fruits)

# Difference of two sets
difference_set = fruits.difference(more_fruits)


# Output: {'apple', 'banana', 'cherry', 'kiwi', 'grape', 'orange'}
print(union_set)

# Output: {'banana'}
print(intersection_set)

# Output: {'cherry', 'apple', 'orange'}
print(difference_set)