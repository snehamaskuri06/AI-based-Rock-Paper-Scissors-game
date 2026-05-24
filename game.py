import random

print("======================================")
print("      ROCK PAPER SCISSORS GAME")
print("======================================")

user_score = 0
computer_score = 0

choices = ["rock", "paper", "scissors"]

while True:

    print("\nChoose:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    user = input("\nEnter your choice: ").lower()

    if user not in choices:
        print("Invalid choice! Try again.")
        continue

    computer = random.choice(choices)

    print("\nComputer chose:", computer)

    # Match Draw
    if user == computer:
        print("Result: Match Draw")

    # User Wins
    elif (
        (user == "rock" and computer == "scissors") or
        (user == "paper" and computer == "rock") or
        (user == "scissors" and computer == "paper")
    ):

        print("Result: You Win!")
        user_score += 1

    # Computer Wins
    else:
        print("Result: Computer Wins!")
        computer_score += 1

    # Display scores
    print("\nScore Board")
    print("You:", user_score)
    print("Computer:", computer_score)

    # Play again
    again = input("\nDo you want to play again? (yes/no): ").lower()

    if again != "yes":
        print("\nFinal Scores")
        print("You:", user_score)
        print("Computer:", computer_score)

        print("\nGame Over")
        break