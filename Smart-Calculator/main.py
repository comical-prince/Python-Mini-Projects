import math as m

def add(a,b):
    return (a+b)

def subtract(a,b):
    return (a-b)

def multiply(a,b):
    return (a*b)

def divide(a,b):
    try:
        return (a/b)
    except ZeroDivisionError:
        return "Cannot divide by zero"

def exponential(a,b):
    return (a**b)

def modulus(a,b):
    return (a%b)

def square(a):
    return (a**2)

def square_root(a):
    if a < 0:
        raise ValueError("Square root of negative number is not allowed")
    return m.sqrt(a)