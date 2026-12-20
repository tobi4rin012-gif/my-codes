def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))

print("Addition:", addition(a, b))
print("Subtraction:", subtraction(a, b))
print("Multiplication:", multiplication(a, b))

if b != 0:
    print("Division:", a / b)
else:
    print("Division: Cannot divide by zero")