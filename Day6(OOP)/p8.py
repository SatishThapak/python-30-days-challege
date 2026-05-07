# Modifying Properties in Objects
# Once an object is created from a class, you can change (modify) the values of its properties. 
# This allows you to update the state of the object at any time.

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

# Create an object
car1 = Car("Toyota", "Corolla", 2020)

# Access properties
print(car1.model)   # Output: Corolla

# Modify property
car1.model = "Camry"

# Check updated property
print(car1.model)   # Output: Camry

