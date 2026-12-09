import math as m


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"


def exponential(a, b):
    return a**b


def modulus(a, b):
    return a % b


def square(a):
    return a**2


def square_root(a):
    if a < 0:
        raise ValueError("Square root of negative number is not allowed")
    return m.sqrt(a)


while True:
    print(
        "1.Addition\n2.Subtraction\n3.Multiplication.\n4.Division\n5.Exponential\n6.modulo\n7.Square\n8.Squareroot\n9.Exit"
    )

    try:
        choice = int(input("Enter operation no: "))
        if choice in range(1, 7):
            a = float(input("Enter first number : "))
            b = float(input("Enter second number : "))
        elif choice in range(7, 9):
            a = float(input("Enter the number : "))
        elif choice == 9:
            break
        match choice:
            case 1:
                print(f"Result : {add(a,b)}")
            case 2:
                print(f"Result : {subtract(a,b)}")

            case 3:
                print(f"Result : {multiply(a,b)}")

            case 4:
                print(f"Result : {divide(a,b)}")

            case 5:
                print(f"Result : {exponential(a,b)}")

            case 6:
                print(f"Result : {modulus(a,b)}")

            case 7:
                print(f"Result : {square(a)}")

            case 8:
                print(f"Result : {square_root(a)}")

            case _:
                print("Enter a valid Operation..")

    except ValueError:
        print("Please enter a numeric value")

