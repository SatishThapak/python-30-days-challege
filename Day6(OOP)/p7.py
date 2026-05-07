# Properties are variables defined inside a class that hold data specific to each object created from that class. 
# They represent the state or attributes of an object. Each object can have different values for these properties, even though they are defined in the same class.

class Car:
    # Class properties (attributes)
    def __init__(self, brand, model, year):
        self.brand = brand   # property to store car brand
        self.model = model   # property to store car model
        self.year  = year    # property to store manufacturing year

# Creating objects from the Car class
car1 = Car("Toyota", "Corolla", 2020)
car2 = Car("Tesla", "Model S", 2022)

# Accessing properties
print(car1.brand)   # Output: Toyota
print(car2.model)   # Output: Model S
print(car1.year)    # Output: 2020
