# Simple Python Operations Program

print("Basic Operations Program")

# Taking input
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Arithmetic Operations
print("\n--- Arithmetic Operations ---")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)

# Comparison Operations
print("\n--- Comparison Operations ---")
print("a > b:", a > b)
print("a < b:", a < b)
print("a == b:", a == b)

# Conditional Statement
print("\n--- Conditional Check ---")
if a > b:
    print("a is greater than b")
elif a < b:
    print("b is greater than a")
else:
    print("Both are equal")

# Loop Example
print("\n--- Loop Example (1 to 5) ---")
for i in range(1, 6):
    print(i)

# Function Example
def square(x):
    return x * x

print("\nSquare of a:", square(a))