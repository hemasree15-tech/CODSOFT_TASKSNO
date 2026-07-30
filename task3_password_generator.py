"""
CODSOFT Python Programming Internship
Task 3: Password Generator

Prompts the user for a desired password length (and optional complexity
options), then generates and displays a random password.
"""

import random
import string


def generate_password(length, use_upper=True, use_digits=True, use_symbols=True):
    chars = string.ascii_lowercase
    if use_upper:
        chars += string.ascii_uppercase
    if use_digits:
        chars += string.digits
    if use_symbols:
        chars += string.punctuation

    if not chars:
        return None

    password = "".join(random.choice(chars) for _ in range(length))
    return password


def get_yes_no(prompt):
    while True:
        ans = input(prompt).strip().lower()
        if ans in ("y", "yes"):
            return True
        if ans in ("n", "no"):
            return False
        print("Please answer y or n.")


def main():
    print("========== PASSWORD GENERATOR ==========")

    while True:
        try:
            length = int(input("\nEnter desired password length: "))
            if length <= 0:
                print("Length must be a positive number.")
                continue
        except ValueError:
            print("Please enter a valid number.")
            continue

        use_upper = get_yes_no("Include uppercase letters? (y/n): ")
        use_digits = get_yes_no("Include numbers? (y/n): ")
        use_symbols = get_yes_no("Include symbols? (y/n): ")

        password = generate_password(length, use_upper, use_digits, use_symbols)
        print(f"\nGenerated Password: {password}")

        again = get_yes_no("\nGenerate another password? (y/n): ")
        if not again:
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
