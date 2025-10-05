from random import randint, choice

# -------------------- GUESS THE NUMBER -------------------- #
def guess_number_game():
    """A simple game where you guess a number between 1 and 100."""
    secret_number = randint(1, 100)
    print("\nI'm thinking of a number between 1 and 100.")
    attempts = 0

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess == secret_number:
                print(f"🎉 Correct! You guessed it in {attempts} tries!")
                break
            elif guess < secret_number:
                print("Too low! Try again.")
            else:
                print("Too high! Try again.")
        except ValueError:
            print("Please enter a valid number.")


# -------------------- ROCK PAPER SCISSORS -------------------- #
def rock_paper_scissors():
    """Classic rock-paper-scissors game against the computer."""
    options = ["rock", "paper", "scissors"]
    win_rules = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

    user_score = 0
    comp_score = 0

    print("\nLet's play Rock, Paper, Scissors!")
    print("Type 'rock', 'paper', or 'scissors' (or type 'quit' to stop).")

    while True:
        user = input("\nYour choice: ").lower()
        if user == "quit":
            break
        if user not in options:
            print("Invalid choice! Please try again.")
            continue

        comp = choice(options)
        print(f"Computer chose: {comp}")

        if user == comp:
            print("It's a tie!")
        elif win_rules[user] == comp:
            print("You win this round!")
            user_score += 1
        else:
            print("Computer wins this round!")
            comp_score += 1

        print(f"Score => You: {user_score} | Computer: {comp_score}")

    print(f"\nFinal Score => You: {user_score} | Computer: {comp_score}")
    print("Thanks for playing!")


# -------------------- MAIN MENU -------------------- #
def main():
    """Main menu to choose a game."""
    while True:
        print("\n========== GAME MENU ==========")
        print("1. Guess the Number")
        print("2. Rock, Paper, Scissors")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == '1':
            guess_number_game()
        elif choice == '2':
            rock_paper_scissors()
        elif choice == '3':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")

        again = input("\nDo you want to go back to the menu? (yes/no): ").strip().lower()
        if again != "yes":
            print("Thank you for playing!")
            break


# -------------------- RUN THE PROGRAM -------------------- #
if __name__ == "__main__":
    main()