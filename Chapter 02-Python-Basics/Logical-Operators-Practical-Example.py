has_card = True
knows_pin = False

# Only allow withdrawal if BOTH are true
if has_card and knows_pin:
    print("Withdrawal successful.")
else:
    print("Access denied.")