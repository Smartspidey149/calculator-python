def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    return a / b
while True:
    try:
        n1 = int(input("Enter first number: "))
        n2 = int(input("Enter second number: "))
        operation = input("What do you want to do? (add, sub, multi, div): ")
        if operation == "add":
            print(add(n1, n2))
        elif operation == "sub":
            print(subtract(n1, n2))
        elif operation == "multi":
            print(multiply(n1, n2))
        elif operation == "div":
            print(divide(n1, n2))
        else:
            print("Invalid operation")

        while True:
            c = input("Wanna continue?? (y/n): ").lower()
            if c in ['y', 'n']:
                break
            print("Invalid input! Please type 'y' to continue or 'n' to stop.")

        if c == 'n':
            print("Exiting calculator. Goodbye!")
            break

    except ValueError:
        print("Please enter a number")

