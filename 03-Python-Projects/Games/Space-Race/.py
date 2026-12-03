import random

def roll_die():
  """Rolls a die and returns a random number between 1 and 6."""
  return random.randint(1, 6)

def update_position(position, roll):
  """Updates the player's position based on the die roll.

  Args:
      position: The current position of the player.
      roll: The number rolled on the die.

  Returns:
      The new position of the player.
  """
  new_position = position + roll
  if new_position > 20:
    return 20  # Don't go past the finish line
  else:
    return new_position

def check_winner(player_position, computer_position):
  """Checks if either player has won the race.

  Args:
      player_position: The current position of the player.
      computer_position: The current position of the computer.

  Returns:
      The name of the winner ("Player" or "Computer") or None if the game continues.
  """
  if player_position >= 20:
    return "Player"
  elif computer_position >= 20:
    return "Computer"
  else:
    return None

def main():
  """Runs the Space Race game."""
  player_position = 0
  computer_position = 0

  while True:
    # Player's turn
    print(f"You are currently at position {player_position}.")
    input("Press Enter to roll the die...")
    die_roll = roll_die()
    player_position = update_position(player_position, die_roll)
    print(f"You rolled a {die_roll}. Your new position is {player_position}.")

    # Check for winner
    winner = check_winner(player_position, computer_position)
    if winner:
      print(f"{winner} wins the Space Race!")
      break

    # Computer's turn (simulated)
    computer_roll = roll_die()
    computer_position = update_position(computer_position, computer_roll)
    print(f"Computer rolled a {computer_roll}. Computer's new position is {computer_position}.")

if __name__ == "__main__":
  main()
