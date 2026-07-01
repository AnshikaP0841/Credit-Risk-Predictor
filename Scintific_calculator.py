import math

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Error!"
    return a / b

def sine(x):
    return math.sin(x)

def cosine(x):
    return math.cos(x)

def tangent(x):
    return math.tan(x)

def degree_to_radian(deg):
    return math.radians(deg)

def radian_to_degree(rad):
    return math.degrees(rad)

def power(base, exp):
    return math.pow(base, exp)

def square_root(x):
    return math.sqrt(x)

def logarithm(x, base = 10):
    return math.log(x, base)

def factorial(x):
    return math.factorial(x)

def main():
    print("\nWelcome to the Python Scientific Calculator!")
    print("Developed as part of internship task.\n")

    while True:

        print("   1. Addition          (a + b)")
        print("   2. Subtraction       (a - b)")
        print("   3. Multiplication    (a * b)")
        print("   4. Division          (a / b)")

        print("   5. Sin(x)            (input in degrees)")
        print("   6. Cos(x)            (input in degrees)")
        print("   7. Tan(x)            (input in degrees)")
        print("   8. Degree to Radian")
        print("   9. Radian to Degree")
        print("  10. Power             (base ^ exp)")
        print("  11. Square Root       (underroot(x))")
        print("  12. Log (base 10)     (log x)")
        print("  13. Factorial         (n!)")
        print("  14. Value of Pi       (π)")

        choice = input("\nEnter your choice (1-14): ").strip()

        try:
            if choice == "1":
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                print(f"\n Result: {a} + {b} = {add(a, b)}")
                