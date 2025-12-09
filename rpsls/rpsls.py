# TODO: Develop a console-based Rock Paper Scissors Lizard Spock game in Python
# Game should be modular, allowing for easy updates or rule changes
# Implement game rules:
# - Scissors decapitate lizard
# - Scissors cuts paper
# - Paper covers rock
# - Rock crushes lizard
# - Lizard poisons Spock
# - Spock smashes scissors
# - Lizard eats paper
# - Paper disproves Spock
# - Spock vaporizes rock
# - Rock crushes scissors
# Include user input for selecting options and display game results

import random

def get_user_choice():
    choices = ['rock', 'paper', 'scissors', 'lizard', 'spock']
    print("Choose an option:")
    for i, choice in enumerate(choices, 1):
        print(f"{i}. {choice}")
    
    user_input = input("Enter your choice (1-5 or name): ").lower().strip()
    
    
    while True:
        if user_input.isdigit() and 1 <= int(user_input) <= 5:
            return choices[int(user_input) - 1]
        elif user_input in choices:
            return user_input
        else:
            print("Invalid choice. Please try again.")
            user_input = input("Enter your choice (1-5 or name): ").lower().strip()

def get_computer_choice():
    choices = ['rock', 'paper', 'scissors', 'lizard', 'spock']
    return random.choice(choices)
def determine_winner(user_choice, computer_choice):
    winning_combinations = {
        'scissors': ['paper', 'lizard'],
        'paper': ['rock', 'spock'],
        'rock': ['lizard', 'scissors'],
        'lizard': ['spock', 'paper'],
        'spock': ['scissors', 'rock']
    }
    if user_choice == computer_choice:
        return "It's a tie!"
    elif computer_choice in winning_combinations[user_choice]:
        return "You win!"
    else:
        return "Computer wins!"
def play_game():
    user_choice = get_user_choice()
    computer_choice = get_computer_choice()
    print(f"You chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")
    result = determine_winner(user_choice, computer_choice)
    print(result)
if __name__ == "__main__":
    play_game()
