try:
    # Code that may raise an exception
    result = 10 / 2
except ZeroDivisionError:
    # Code to handle the exception
    print("Error: Cannot divide by zero.")
else:
    # Code to run if no exceptions occur
    print("The result is:", result)
finally:
    # Code to always run
    print("Execution complete.")