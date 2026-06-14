import random

user_score = 0
computer_score = 0

print("=================================")
print("   ROCK PAPER SCISSORS GAME")
print("=================================")
print("Instructions:")
print("Enter Rock, Paper, or Scissors.")
print("Type 'quit' anytime to exit.")
print()

while True:
    user_choice = input("Choose Rock, Paper, or Scissors: ").lower()

    if user_choice == "quit":
        break

    if user_choice not in ["rock", "paper", "scissors"]:
        print("Invalid choice! Please try again.\n")
        continue

    computer_choice = random.choice(["rock", "paper", "scissors"])

    print(f"\nYou chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    # Determine winner
    if user_choice == computer_choice:
        print("It's a Tie!")
    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "paper" and computer_choice == "rock")
        or (user_choice == "scissors" and computer_choice == "paper")
    ):
        print("You Win!")
        user_score += 1
    else:
        print("Computer Wins!")
        computer_score += 1

    print("\nCurrent Scores:")
    print(f"Your Score: {user_score}")
    print(f"Computer Score: {computer_score}")

    play_again = input("\nDo you want to play another round? (yes/no): ").lower()

    if play_again != "yes":
        break

    print()

print("\n=================================")
print("         GAME OVER")
print("=================================")
print(f"Final Your Score: {user_score}")
print(f"Final Computer Score: {computer_score}")

if user_score > computer_score:
    print("Congratulations! You won the game.")
elif computer_score > user_score:
    print("Computer won the game.")
else:
    print("The game ended in a tie.")