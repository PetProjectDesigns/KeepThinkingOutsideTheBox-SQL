class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        return f"{self.name} says Woof!"

# Creating an object of the Dog class
my_dog = Dog("Buddy", 3)

# Using the object's methods
print(my_dog.bark())    # Output: Buddy says Woof!