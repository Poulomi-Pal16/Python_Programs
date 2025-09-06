# rock_paper_sicsor
import random
import os

LEADERBOARD_FILE = "leaderboard.txt"

def get_user_choice():
    while True:
        choice = input("Enter rock, paper or scissors (or 'q' to quit): ").lower()
        if choice in ['rock', 'paper', 'scissors', 'q']:
            return choice
        else:
            print("Invalid input. Try again!")

def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors'])

def determine_winner(user, computer):
    if user == computer:
        return 'tie'
    elif (user == 'rock' and computer == 'scissors') or \
         (user == 'paper' and computer == 'rock') or \
         (user == 'scissors' and computer == 'paper'):
        return 'user'
    else:
        return 'computer'

def load_leaderboard():
    if not os.path.exists(LEADERBOARD_FILE):
        return []
    with open(LEADERBOARD_FILE, "r") as file:
        lines = file.readlines()
        scores = []
        for line in lines:
            name, score = line.strip().split(',')
            scores.append((name, int(score)))
        return scores

def save_leaderboard(scores):
    with open(LEADERBOARD_FILE, "w") as file:
        for name, score in scores:
            file.write(f"{name},{score}\n")

def display_leaderboard():
    print("\n🏆 Leaderboard - Top 5 🏆")
    scores = load_leaderboard()
    scores.sort(key=lambda x: x[1], reverse=True)
    for i, (name, score) in enumerate(scores[:5], 1):
        print(f"{i}. {name} - {score} points")
    print()

# Game logic
user_score = 0
computer_score = 0
rounds_played = 0

print("🎮 Welcome to Rock-Paper-Scissors Game!")
display_leaderboard()

while True:
    user_choice = get_user_choice()
    if user_choice == 'q':
        break

    computer_choice = get_computer_choice()
    print(f"Computer chose: {computer_choice}")

    result = determine_winner(user_choice, computer_choice)

    if result == 'tie':
        print("It's a tie!")
    elif result == 'user':
        print("You win this round!")
        user_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

    rounds_played += 1
    print(f"Score => You: {user_score}, Computer: {computer_score}")
    print("-" * 30)

# Final Score Display
print("\n🛑 Game Over!")
print(f"Rounds Played: {rounds_played}")
print(f"Final Score => You: {user_score}, Computer: {computer_score}")

# Leaderboard Update
if user_score > computer_score:
    print("🎉 Congratulations, you won the game!")
    name = input("Enter your name for the leaderboard: ")
    scores = load_leaderboard()
    scores.append((name, user_score))
    save_leaderboard(scores)
    display_leaderboard()
elif user_score < computer_score:
    print("😔 Better luck next time!")
else:
    print("😐 It's a draw!")