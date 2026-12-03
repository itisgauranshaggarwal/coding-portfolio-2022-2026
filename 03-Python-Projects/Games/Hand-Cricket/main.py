import random

def is_odd(number):
    """Checks if a number is odd.

    Args:
        number: The number to check.

    Returns:
        True if the number is odd, False otherwise.
    """

    return number % 2 != 0

def playgame():
    """Plays a game of Odd or Even against the computer with batting/bowling choice."""

    while True:
        player_choice = input("Choose odd or even (o/e): ").lower()

        if player_choice not in ("o", "e"):
            print("Invalid choice. Please enter 'o' for odd or 'e' for even.")
            continue

        computer_choice = None
        while computer_choice == None:
         if player_choice == 'o':
             computer_choice = 'eve'
         else:
             computer_choice = 'odd'

        print(f"Computer chose {computer_choice} ")
        player_number = None
        while player_number is None:
            try:
                player_number = int(input("Enter your number: "))
            except ValueError:
                print("Invalid input. Please enter an integer.")

        computer_number = random.randint(1, 100)  # Choose a random number between 1 and 10
        print(f"Computer chose number {computer_number}.")

        total = player_number + computer_number
        if is_odd(total):
            if player_choice == "o":
                print("You win! The sum is odd.")
                winner_choice = input("Choose batting or bowling (b/t): ").lower()
                if winner_choice not in ("b", "t"):
                    print("Invalid choice. Please enter 'b' for batting or 't' for bowling.")
                    continue
                if winner_choice == "b":
                    computer_choice = 'bowling'
                elif winner_choice == 't':
                     computer_choice = 'batting'
                # Implement logic for batting/bowling based on winner_choice
            else:
                print("You lose. The sum is odd.")
                computer_choice = random.choice(["batting", "bowling"])
                print(f"Computer wins and chooses {computer_choice}.")
                # Implement logic for computer's batting/bowling choice
        else:
            if player_choice == "e":
                print("You win! The sum is even.")
                winner_choice = input("Choose batting or bowling (b/t): ").lower()
                if winner_choice not in ("b", "t"):
                    print("Invalid choice. Please enter 'b' for batting or 't' for bowling.")
                    return
                else:
                    pass
                if winner_choice == "b":
                    computer_choice = 'bowling'
                elif winner_choice == 't':
                     computer_choice = 'batting'
                # Implement logic for batting/bowling based on winner_choice
            else:
                print("You lose. The sum is even.")
                computer_choice = random.choice(["batting", "bowling"])
                print(f"Computer wins and chooses {computer_choice}.")
                # Implement logic for computer's batting/bowling choice


        if computer_choice == "batting":
             player_move = input("Roll Your Number (1-20)")
             if player_move < 0 or player_move > 20:
                print('Write No. between 0 and 20(eg 5)')
             computer_move = random.randint(1,20)
             computer_points = 0
             if player_move != computer_move:
                  computer_points = computer_points + computer_move
                  return
             else:
                  print("Computer's turn is over. Now Your Turn.")

        elif computer_choice == 'bowling':
             pass









while True:
    play_again = input("Play again? (y/n): ").lower()
    if play_again not in ("y", "n"):
                print("Invalid choice. Please enter 'y' to play again or 'n' to quit.")
                continue
    if play_again == "n":
                break

if __name__ == "__main__":
    playgame()
