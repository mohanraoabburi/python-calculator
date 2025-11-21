

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero."
    return a / b

print("===== Simple Python Calculator =====")
print("Select Operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = input("Enter your choice (1/2/3/4): ")

if choice in ['1', '2', '3', '4']:
    n1 = float(input("Enter first number: "))
    n2 = float(input("Enter second number: "))

    if choice == '1':
        print("Result:", add(n1, n2))
    elif choice == '2':
        print("Result:", subtract(n1, n2))
    elif choice == '3':
        print("Result:", multiply(n1, n2))
    elif choice == '4':
        print("Result:", divide(n1, n2))

else:
    print("Invalid Input! Please choose 1, 2, 3, or 4.")
