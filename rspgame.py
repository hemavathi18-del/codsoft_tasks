import random

print("-----------ROCK,PAPER,SCISSORS GAME-----------")

while True:
    choices = ["rock", "paper", "scissors"]

    user = input("\nEnter your choice (rock/paper/scissors):").lower()

    if user not in choices:
        print("Invalid choice entered...")
        print("Please, Enter valid choice...")
        continue

    computer = random.choice(choices)

    print("Your choice:", user)
    print("Computer choice:", computer)

    if user == computer:
        print("\nResult: It's a tie")

    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("\nResult: You win!")

    else:
        print("\nResult: Computer win!")

    again = input("If you want to play again (yes/no):").lower()

    if again != "yes":
        print("\nThank you for playing!")
        break