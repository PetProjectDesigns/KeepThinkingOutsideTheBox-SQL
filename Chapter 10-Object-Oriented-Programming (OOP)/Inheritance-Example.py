class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        raise NotImplementedError("Subclass must implement abstract method")

class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow!"

class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof!"

# Creating objects of the subclasses
my_cat = Cat("Whiskers")
my_dog = Dog("Rex")

print(my_cat.speak())   # Output: Whiskers says Meow!
print(my_dog.speak())   # Output: Rex says Woof!