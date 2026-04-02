# Multiple Parameters
class Person:
    def __init__(self, name, age, city, country):
        self.name = name
        self.age = age
        self.city = city
        self.country = country

    def introduce(self):
        return f"My name is {self.name}, I'm {self.age} years old, from {self.city}, {self.country}."

p1 = Person("Satish", 30, "Hyderabad", "India")
print(p1.introduce())
