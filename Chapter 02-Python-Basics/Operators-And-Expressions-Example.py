item1_price = 19.99
item2_price = 9.99
is_member = True

# Addition: Summing up the items
subtotal = item1_price + item2_price 

# Conditional Expression: 10% discount if is_member is True, else 0%
discount = 0.10 if is_member else 0.0  

# Multiplication: Applying the discount
# (1 - 0.10) results in 0.90, which is 90% of the original price
total_price = subtotal * (1 - discount)  

print(f"Subtotal: {subtotal}")
print(f"Discount: {discount}")
print(f"Total Price: {total_price}")