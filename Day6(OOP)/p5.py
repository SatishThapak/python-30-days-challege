# Create the Dog class
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        return f"{self.name} says Woof!"

# Create an object
d1 = Dog("Tommy", 3)

# Call the bark method
print(d1.bark())
