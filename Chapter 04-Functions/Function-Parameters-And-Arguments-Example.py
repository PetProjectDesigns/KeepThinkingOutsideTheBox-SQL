def greet(name, greeting="Hello"):
    """
    Greets a person using the provided name and greeting.
    
    Parameters:
    - name (str): The name of the person to greet
    - greeting (str): Optional greeting phrase (default is "Hello")
    """
    print(f"{greeting}, {name}!")

# Example 1: Positional argument
greet("Alice")  # "Hello" is used as the default greeting

# Example 2: Both arguments provided
greet("Bob", "Hi")  # Overrides default greeting

# Example 3: Keyword arguments
greet(name="Charlie", greeting="Welcome")

# Example 4: Mixing positional and keyword
greet("Dana", greeting="Hey")