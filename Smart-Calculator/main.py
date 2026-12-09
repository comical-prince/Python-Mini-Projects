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


history = []
result = 0
while True:
    print(
        "1.Addition\n2.Subtraction\n3.Multiplication.\n4.Division\n5.Exponential\n6.modulo\n7.Square\n8.Squareroot\n9.History\n10.Exit"
    )
    print("--" * 30)

    try:
        choice = int(input("Enter operation no: "))

        if choice == 10:
            break

        elif choice == 9:
            print(f"History : {history}")
            continue

        elif choice in range(1, 7):
            a = float(input("Enter first number : "))
            b = float(input("Enter second number : "))

        elif choice in range(7, 9):
            a = float(input("Enter the number : "))

        else:
            print("Enter a valid Operation..")
            continue

        match choice:
            case 1:
                result = add(a, b)

            case 2:
                result = subtract(a, b)

            case 3:
                result = multiply(a, b)

            case 4:
                result = divide(a, b)

            case 5:
                result = exponential(a, b)

            case 6:
                result = modulus(a, b)

            case 7:
                result = square(a)

            case 8:
                result = square_root(a)

        print(f"Result : {result}")

        if not isinstance(result, str):
            if len(history) < 10:
                history.append(result)
            else:
                history.pop(0)
                history.append(result)

    except ValueError:
         print("Please enter a numeric value")


    print("==" * 30)