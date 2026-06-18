import random

def get_computer_choice():
    choices = ['rock', 'paper', 'scissors']
    return random.choice(choices)

def determine_winner(user, computer):
    if user == computer:
        return 'tie'
    
    # Check all win conditions for the user
    if (user == 'rock' and computer == 'scissors') or \
       (user == 'paper' and computer == 'rock') or \
       (user == 'scissors' and computer == 'paper'):
        return 'user'
    
    return 'computer'

def main():
    print("=======================================")
    print("  Welcome to Rock, Paper, Scissors!   ")
    print("=======================================")
    
    # Initialize scores
    user_score = 0
    computer_score = 0
    
    valid_choices = ['rock', 'paper', 'scissors']

    while True:
        # 1. Get and validate user input
        user_choice = input("\nChoose rock, paper, or scissors (or 'quit' to exit): ").strip().lower()
        
        if user_choice == 'quit':
            break
            
        if user_choice not in valid_choices:
            print("Invalid choice! Please type 'rock', 'paper', or 'scissors'.")
            continue

        # 2. Get computer choice
        computer_choice = get_computer_choice()
        
        print(f"\nYou chose: {user_choice.capitalize()}")
        print(f"Computer chose: {computer_choice.capitalize()}")

        # 3. Game Logic & Result Display
        result = determine_winner(user_choice, computer_choice)
        
        if result == 'tie':
            print("It's a tie!")
        elif result == 'user':
            print("🎉 You win this round!")
            user_score += 1
        else:
            print("😢 Computer wins this round!")
            computer_score += 1

        # 4. Score Tracking Display
        print(f"Score -> You: {user_score} | Computer: {computer_score}")
        
        # 5. Play Again prompt
        play_again = input("\nWant to play another round? (y/n): ").strip().lower()
        if play_again != 'y' and play_again != 'yes':
            break

    print("\n=======================================")
    print("              FINAL SCORE              ")
    print(f"  You: {user_score}  |  Computer: {computer_score}")
    print("  Thanks for playing! Goodbye!         ")
    print("=======================================")

if __name__ == "__main__":
    main()