import tkinter as tk

# Global variables
currentPlayer = "X"
buttons = []

def check_winner():
  global currentPlayer
  # Check rows
  for i in range(3):
    if buttons[i*3]["text"] == currentPlayer and buttons[i*3+1]["text"] == currentPlayer and buttons[i*3+2]["text"] == currentPlayer:
      return currentPlayer
  # Check columns
  for i in range(3):
    if buttons[i]["text"] == currentPlayer and buttons[i+3]["text"] == currentPlayer and buttons[i+6]["text"] == currentPlayer:
      return currentPlayer
  # Check diagonals
  if buttons[0]["text"] == currentPlayer and buttons[4]["text"] == currentPlayer and buttons[8]["text"] == currentPlayer:
    return currentPlayer
  if buttons[2]["text"] == currentPlayer and buttons[4]["text"] == currentPlayer and buttons[6]["text"] == currentPlayer:
    return currentPlayer

  # Check for tie
  for button in buttons:
    if button["text"] == "":
      return None
  return "Tie"

def click(button):
  global currentPlayer
  if button["text"] == "":
    button["text"] = currentPlayer
    winner = check_winner()
    if winner:
      show_message(winner)
    else:
      currentPlayer = "X" if currentPlayer == "O" else "O"

def show_message(winner):
  message = f"Winner: {winner}" if winner != "Tie" else "It's a tie!"
  tk.messagebox.showinfo("Tic Tac Toe", message)
  reset_game()

def reset_game():
  global currentPlayer, buttons
  currentPlayer = "X"
  for button in buttons:
    button["text"] = ""

# Create the main window
window = tk.Tk()
window.title("Tic Tac Toe")

# Create the game board
game_board_frame = tk.Frame(window)
game_board_frame.pack()

for i in range(3):
  for j in range(3):
    button = tk.Button(game_board_frame, text="", font=("Arial", 40), width=3, height=1, command=lambda b=button: click(b))
    button.grid(row=i, column=j)
    buttons.append(button)

# Create a new game button
new_game_button = tk.Button(window, text="New Game", command=reset_game)
new_game_button.pack(pady=10)

window.mainloop()
