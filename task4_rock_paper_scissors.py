"""
CODSOFT Python Programming Internship
Task 4: Rock-Paper-Scissors Game

User plays against the computer. Tracks score across multiple rounds.
"""

import random

CHOICES = ["rock", "paper", "scissors"]

BEATS = {
    "rock": "scissors",
    "scissors": "paper",
    "paper": "rock",
}


def get_user_choice():
    while True:
        choice = input("Choose rock, paper, or scissors: ").strip().lower()
        if choice in CHOICES:
            return choice
        print("Invalid choice. Please type rock, paper, or scissors.")


def determine_winner(user, computer):
    if user == computer:
        return "tie"
    if BEATS[user] == computer:
        return "user"
    return "computer"


def main():
    print("========== ROCK - PAPER - SCISSORS ==========")
    user_score = 0
    computer_score = 0

    while True:
        user_choice = get_user_choice()
        computer_choice = random.choice(CHOICES)

        print(f"\nYou chose: {user_choice}")
        print(f"Computer chose: {computer_choice}")

        result = determine_winner(user_choice, computer_choice)

        if result == "tie":
            print("It's a tie!")
        elif result == "user":
            print("You win this round!")
            user_score += 1
        else:
            print("Computer wins this round!")
            computer_score += 1

        print(f"\nScore -> You: {user_score} | Computer: {computer_score}")

        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("\nFinal Score:")
            print(f"You: {user_score} | Computer: {computer_score}")
            if user_score > computer_score:
                print("Congratulations, you won overall!")
            elif user_score < computer_score:
                print("Computer won overall. Better luck next time!")
            else:
                print("Overall it's a tie!")
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
