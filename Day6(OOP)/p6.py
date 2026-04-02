# The self Parameter: 

# In Python, the self parameter is a reference to the current instance of the class. 
# It allows each method to access and modify the attributes and other methods of that specific object. 
# Without self, Python wouldn’t know which object’s data you’re referring to.

class Person:
    def __init__(self, name, age):
        self.name = name   # self.name belongs to this instance
        self.age = age     # self.age belongs to this instance

    def greet(self):
        print("Hello, my name is " + self.name)

p1 = Person("Satish", 35)
p1.greet()
