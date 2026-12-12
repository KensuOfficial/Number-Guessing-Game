import random


def play_game():
    # 1. Welcome message and rules
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    print(
        "You have limited number of chances to guess it based on your chosen difficulty."
    )
    print("(Type 'quit' at anytime to exit the game.)\n")

    # 2. Difficulty selection
    print("Please select the level of difficulty:")
    print("1. Easy (10 Chances)")
    print("2. Medium (5 Chances)")
    print("3. Hard (3 Chances)")

    chances = 0
    while chances == 0:
        choice = input("\nEnter your choice (1, 2, or 3): ").strip()
        if choice == "1":
            chances = 10
            print("\nGreat! You have selected the Easy difficulty level.")
        elif choice == "2":
            chances = 5
            print("\nGreat! You have selected the Medium difficulty level.")
        elif choice == "3":
            chances = 3
            print("\nGreat! You have selected the Hard difficulty level.")
        elif choice in ("quit"):
            print("Thanks for playing! Goodbye.")
            return
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

    print("Let's start the game!\n")
    # 3. Randomly select a number between 1 and 100
    secret_number = random.randint(1, 100)
    attempts = 0

    # 4. Main game loop
    while attempts < chances:
        user_input = input("Enter your guess: ").strip().lower()

        if user_input in ("quit"):
            print(
                f"\nYou quit the game. The secret number was {secret_number}. Goodbye!"
            )
            return

        if not user_input.isdigit():
            print(
                "Invalid input. Please enter a valid number between 1 and 100 (or 'quit' to quit)."
            )
            continue

        guess = int(user_input)
        attempts += 1

        # 5. Check guess and provide feedback
        if guess == secret_number:
            print(
                f"Congratulations! you guessed the corrrect number in {attempts} attempts."
            )
            return
        elif guess < secret_number:
            print(f"Incorrect! The number is greater than {guess}.")
        elif guess > secret_number:
            print(f"Incorrect! The number is less than {guess}.")

        remaining = chances - attempts
        if remaining > 0:
            print(f"You have {remaining} chances left.\n")

    # 6. End game when out of chances
    print(
        f"\nGame Over! You've run out of chances. The correct number was {secret_number}."
    )


if __name__ == "__main__":
    play_game()
