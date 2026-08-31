import random

# Game choices
choices = ["rock", "paper", "scissors"]

# Scores
user_score = 0
computer_score = 0

print("=" * 40)
print("     ROCK PAPER SCISSORS GAME")
print("=" * 40)

while True:
    # User input
    user_choice = input(
        "\nChoose rock, paper, or scissors: "
    ).lower().strip()

    # Check valid input
    if user_choice not in choices:
        print("Invalid choice!")
        print("Please choose rock, paper, or scissors.")
        continue

    # Computer makes a random choice
    computer_choice = random.choice(choices)

    # Display choices
    print("\nYour choice      :", user_choice)
    print("Computer's choice:", computer_choice)

    # Decide winner
    if user_choice == computer_choice:
        print("Result: It's a tie!")

    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "paper" and computer_choice == "rock")
        or (user_choice == "scissors" and computer_choice == "paper")
    ):
        print("Result: You win!")
        user_score += 1

    else:
        print("Result: Computer wins!")
        computer_score += 1

    # Display score
    print("\n--------- SCORE ---------")
    print("Your score     :", user_score)
    print("Computer score :", computer_score)

    # Play again
    play_again = input(
        "\nDo you want to play again? (yes/no): "
    ).lower().strip()

    if play_again != "yes":
        print("\n" + "=" * 40)
        print("          GAME OVER")
        print("=" * 40)
        print("Final Score")
        print("Your score     :", user_score)
        print("Computer score :", computer_score)
        print("Thanks for playing!")
        break