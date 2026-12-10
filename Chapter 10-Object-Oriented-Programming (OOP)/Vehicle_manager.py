# vehicle_manager.py

class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def start_engine(self):
        return f"The {self.year} {self.make} {self.model} engine is now running."

# Car inherits from Vehicle
class Car(Vehicle):
    def start_engine(self):
        return f"The {self.year} {self.make} {self.model} car engine is now running."

# Truck inherits from Vehicle
class Truck(Vehicle):
    def start_engine(self):
        return f"The {self.year} {self.make} {self.model} truck engine is now running."

# Motorcycle adds a unique 'type' attribute
class Motorcycle(Vehicle):
    def __init__(self, make, model, year, motorcycle_type):
        # super() links back to the parent class (Vehicle)
        super().__init__(make, model, year)
        self.type = motorcycle_type

    def __str__(self):
        return f"{self.year} {self.make} {self.model}, Type: {self.type}"

# Instantiate vehicles
vehicles = [
    Car("Toyota", "Corolla", 2020),
    Truck("Ford", "F-150", 2019),
    Motorcycle("Harley-Davidson", "Street 750", 2021, "Cruiser")
]

# Demonstrate polymorphism
print("Engine Start Messages:")
for vehicle in vehicles:
    print(vehicle.start_engine())

# Show special method output
print("\nMotorcycle Description:")
print(vehicles[-1]) # This calls the __str__ method