"""
CODSOFT Python Programming Internship
Task 2: Simple Calculator

Prompts user for two numbers and an operation, then displays the result.
Loops so the user can perform multiple calculations.
"""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    print("========== SIMPLE CALCULATOR ==========")
    operations = {
        "1": ("Addition (+)", add),
        "2": ("Subtraction (-)", subtract),
        "3": ("Multiplication (*)", multiply),
        "4": ("Division (/)", divide),
    }

    while True:
        print("\nSelect operation:")
        for key, (label, _) in operations.items():
            print(f"{key}. {label}")
        print("5. Exit")

        choice = input("Enter choice (1-5): ").strip()

        if choice == "5":
            print("Goodbye!")
            break

        if choice not in operations:
            print("Invalid choice, try again.")
            continue

        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")

        label, func = operations[choice]
        result = func(num1, num2)
        print(f"\nResult: {num1} {label.split('(')[1][0]} {num2} = {result}")


if __name__ == "__main__":
    main()
