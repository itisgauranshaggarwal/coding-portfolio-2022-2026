import random

def number_guessing_game():
    print("Welcome to the Number Guessing Game!\n\n")
    print("Enjoy and Have Fun !!!!")
    
    # Set the range for the random number
    lower_limit = 1
    upper_limit = 10
    secret_number = random.randint(lower_limit, upper_limit)
    
    # Set the number of allowed guesses
    max_attempts = 10
    attempts = 0
    
    while attempts < max_attempts:
        # Get user's guess
        try:
            guess = int(input(f"Guess the number between {lower_limit} and {upper_limit}: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue
        
        # Check the guess
        if guess == secret_number:
            print(f"Congratulations! You guessed the correct number {secret_number} in {attempts + 1} attempts.")
            break
        elif guess < secret_number:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")
        
        attempts += 1
    
    if attempts == max_attempts:
        print(f"Sorry, you've reached the maximum number of attempts. The correct number was {secret_number}.")

# Run the game
number_guessing_game()