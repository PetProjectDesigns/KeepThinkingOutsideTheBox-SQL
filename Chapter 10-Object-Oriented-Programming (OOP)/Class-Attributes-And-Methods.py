class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def start_engine(self):
        return f"The {self.year} {self.make} {self.model} engine is now running."

# Creating an object of the Car class
my_car = Car("Toyota", "Corolla", 2020)

# Accessing attributes and methods
print(my_car.make)  # Output: Toyota
print(my_car.start_engine())    # Output: The 2020 Toyota Corolla engine is now running.