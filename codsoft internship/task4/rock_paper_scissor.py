import random

def computer_choice():
    return random.choice(["rock", "paper", "scissor"])

def get_winner(user, computer):
    if user == computer:
        return "tie"
    elif (user == "rock" and computer == "scissor") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissor" and computer == "paper"):
        return "user"
    else:
        return "computer"

print(" Rock-Paper-Scissor Game ")

user_score = 0
computer_score = 0

while True:
    print("\nChoose one: rock / paper / scissor")
    user_choice = input("Your choice: ").lower()

    if user_choice not in ["rock", "paper", "scissor"]:
        print("Invalid input")
        continue

    computers_choice = computer_choice()
    print(f" You chose: {user_choice}")
    print(f" Computer chose: {computers_choice}")

    result = get_winner(user_choice, computers_choice)

    if result == "tie":
        print( "It's a tie")
    elif result == "user":
        print("You win")
        user_score += 1
    else:
        print("Computer wins")
        computer_score += 1

    print(f" Score → You: {user_score} | Computer: {computer_score}")

    play_again = input("Wanna Play again? (y/n): ").lower()
    if play_again != "y":
        print("\nThanks for playing.. Final score:")
        print(f" You: {user_score} | Computer: {computer_score}")
        break
