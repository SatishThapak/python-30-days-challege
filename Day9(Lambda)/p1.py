# Key Features of Lambda Functions
# 1. Anonymous         : No name is required.
# 2. Single Expression : Cannot contain multiple statements.
# 3. Compact           : Useful for short-lived operations.
# 4. Return Value      : Automatically returns the result of the expression.

# Syntax : lambda arguments : expression

add = lambda a, b: a + b   # Here, lambda takes two arguments (a & b) and returns their sum.
print(add(5, 3))  


# Conditional Logic

check = lambda x: "Positive" if x > 0 else "Negative" if x < 0 else "Zero"
print(check(5))   # Output: Positive
print(check(-3))  # Output: Negative
print(check(0))   # Output: Zero

# Lambda with Built-in Functions

# Using with map()
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(doubled)  

# Using Lambda with filter()
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
print(odd_numbers)

# Using Lambda with sorted()
students = [("kumar", 25), ("Satish", 22), ("Thapak", 28)]
sorted_students = sorted(students, key=lambda x: x[1])
print(sorted_students)
