# OOP Assignment

# Base Class
class Vehicle:
    def move(self):
        print("Vehicle is moving")

# Subclass Car
class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

# Subclass Plane
class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

# Example of a custom class with attributes and methods
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
    
    def call(self, number):
        print(f"Calling {number} from {self.brand} {self.model}...")
    
    def info(self):
        print(f"{self.brand} {self.model} with {self.storage}GB storage")

if __name__ == "__main__":
    # Polymorphism Example
    vehicles = [Car(), Plane()]
    for v in vehicles:
        v.move()
    
    # Custom Class Example
    phone1 = Smartphone("Apple", "iPhone 14", 256)
    phone1.info()
    phone1.call("+123456789")
