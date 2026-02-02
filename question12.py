# ---------------- Calculator Functions ----------------

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


def calculator_menu():
    print("\n--- Calculator ---")
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("1. Add\n2. Subtract\n3. Multiply\n4. Divide")
    ch = input("Enter choice: ")

    if ch == "1":
        print("Result:", add(a, b))
    elif ch == "2":
        print("Result:", subtract(a, b))
    elif ch == "3":
        print("Result:", multiply(a, b))
    elif ch == "4":
        print("Result:", divide(a, b))
    else:
        print("Invalid choice")


# ---------------- String Functions ----------------

def reverse_string(s):
    return s[::-1]


def string_length(s):
    return len(s)


def to_uppercase(s):
    return s.upper()


def string_menu():
    print("\n--- String Operations ---")
    s = input("Enter a string: ")
    print("1. Reverse\n2. Length\n3. Uppercase")
    ch = input("Enter choice: ")

    if ch == "1":
        print("Result:", reverse_string(s))
    elif ch == "2":
        print("Length:", string_length(s))
    elif ch == "3":
        print("Result:", to_uppercase(s))
    else:
        print("Invalid choice")


# ---------------- Number Utilities ----------------

def check_even_odd(n):
    return "Even" if n % 2 == 0 else "Odd"


def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact


def prime_check(n):
    if n <= 1:
        return "Not Prime"
    for i in range(2, n):
        if n % i == 0:
            return "Not Prime"
    return "Prime"


def number_menu():
    print("\n--- Number Utilities ---")
    n = int(input("Enter a number: "))
    print("1. Even/Odd\n2. Factorial\n3. Prime Check")
    ch = input("Enter choice: ")

    if ch == "1":
        print(check_even_odd(n))
    elif ch == "2":
        print("Factorial:", factorial(n))
    elif ch == "3":
        print(prime_check(n))
    else:
        print("Invalid choice")


# ---------------- Main Menu ----------------

def main():
    while True:
        print("\n--- Utility Application ---")
        print("1. Calculator")
        print("2. String Operations")
        print("3. Number Utilities")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            calculator_menu()
        elif choice == "2":
            string_menu()
        elif choice == "3":
            number_menu()
        elif choice == "4":
            print("Exiting application...")
            break
        else:
            print("Invalid choice!")


# Run Program
main()
