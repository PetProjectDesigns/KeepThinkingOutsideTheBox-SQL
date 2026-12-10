class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        # Note the space: return f"..."
        return f"{self.name}, {self.age} years old"

person = Person("Alice", 30)
print(person)