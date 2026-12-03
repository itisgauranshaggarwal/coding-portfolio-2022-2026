import tkinter as tk
from tkinter import font, messagebox
import random

def play_game(player_choice):
    choices = ["rock", "paper", "scissors"]
    computer_choice = random.choice(choices)

    result = ""
    if player_choice == computer_choice:
        result = "It's a tie!"
    elif (
        (player_choice == "rock" and computer_choice == "scissors") or
        (player_choice == "paper" and computer_choice == "rock") or
        (player_choice == "scissors" and computer_choice == "paper")
    ):
        result = "You won!"
    else:
        result = "Computer won!"

    messagebox.showinfo("Result", f"You chose {player_choice}\nComputer chose {computer_choice}\n{result}")

def open_number_guessing():
     # Function to open the Number Guessing game
    window.withdraw()  # Hide the main window temporarily

    # Create a new window for the Number Guessing game
    guessing_window = tk.Toplevel(window)
    guessing_window.title("Number Guessing Game")
    guessing_window.geometry("400x300")
    guessing_window.configure(bg="#3498db")  # Updated background color

    # Number to guess
    secret_number = random.randint(1, 10)

    # Variables
    guess_var = tk.StringVar()
    feedback_var = tk.StringVar()
    feedback_var.set("Guess a number between 1 and 10")

    # Function to check the guess
    def check_guess():
        try:
            guess = int(guess_var.get())
            if guess == secret_number:
                feedback_var.set("Congratulations! You guessed the correct number.")
            elif guess < secret_number:
                feedback_var.set("Too low! Try again.")
            else:
                feedback_var.set("Too high! Try again.")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number.")

    # Create widgets for the Number Guessing game
    label = tk.Label(guessing_window, text="Number Guessing Game", font=("Arial", 16, 'bold'), fg="#fff", bg="#3498db")  # Updated font and color
    label.pack(pady=10)

    entry_guess = tk.Entry(guessing_window, textvariable=guess_var, font=('Arial', 12))
    entry_guess.pack(pady=10)

    button_check = tk.Button(guessing_window, text="Check Guess", command=check_guess, font=('Arial', 12, 'bold'), bg='#2ecc71', fg='#fff', padx=10, pady=5, borderwidth=2, relief='ridge')  # Updated button color
    button_check.pack(pady=10)

    label_feedback = tk.Label(guessing_window, textvariable=feedback_var, font=('Arial', 12), fg="#fff", bg="#3498db")  # Updated font and color
    label_feedback.pack(pady=10)

    # Function to close the Number Guessing window
    def close_guessing_window():
        guessing_window.destroy()
        window.deiconify()  # Restore the main window

    button_close = tk.Button(guessing_window, text="Close", command=close_guessing_window, font=('Arial', 12, 'bold'), bg='#e74c3c', fg='#fff', padx=10, pady=5, borderwidth=2, relief='ridge')  # Updated button color
    button_close.pack(pady=10)

def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def check_winner(board, player):
    # Check rows, columns, and diagonals
    for i in range(3):
        if all(cell == player for cell in board[i]) or all(board[j][i] == player for j in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)) or all(board[i][2 - i] == player for i in range(3)):
        return True
    return False

def is_board_full(board):
    return all(all(cell != ' ' for cell in row) for row in board)

def open_tic_tac_toe():
    board = [[' ' for _ in range(3)] for _ in range(3)]
    current_player = 'X'

    def on_click(row, col):
        nonlocal current_player
        if board[row][col] == ' ':
            board[row][col] = current_player
            update_buttons()
            if check_winner(board, current_player):
                messagebox.showinfo("Tic Tac Toe", f"Player {current_player} wins!")
                tic_tac_toe_window.destroy()
                window.deiconify()
            elif is_board_full(board):
                messagebox.showinfo("Tic Tac Toe", "It's a tie!")
                tic_tac_toe_window.destroy()
                window.deiconify()
            else:
                current_player = 'O' if current_player == 'X' else 'X'

    def update_buttons():
        for i in range(3):
            for j in range(3):
                buttons[i][j]['text'] = board[i][j]

    tic_tac_toe_window = tk.Toplevel(window)
    tic_tac_toe_window.title("Tic Tac Toe Game")
    tic_tac_toe_window.geometry("300x300")
    tic_tac_toe_window.configure(bg="#e67e22")  # Updated background color

    buttons = [[tk.Button(tic_tac_toe_window, text=' ', font=('Arial', 16, 'bold'), width=6, height=3, command=lambda row=i, col=j: on_click(row, col)) for j in range(3)] for i in range(3)]

    for i in range(3):
        for j in range(3):
            buttons[i][j].grid(row=i, column=j, padx=5, pady=5)

    def close_tic_tac_toe_window():
        tic_tac_toe_window.destroy()
        window.deiconify()

    button_close = tk.Button(tic_tac_toe_window, text="Close", command=close_tic_tac_toe_window, font=('Arial', 12, 'bold'), bg='#e74c3c', fg='#fff', padx=10, pady=5, borderwidth=2, relief='ridge')  # Updated button color
    button_close.pack(pady=10)
def open_rock_paper_scissors():
    window.withdraw()  # Hide the main window temporarily

    # Create a new window for the Rock, Paper, Scissors game
    rock_paper_scissors_window = tk.Toplevel(window)
    rock_paper_scissors_window.title("Rock, Paper, Scissors Game")
    rock_paper_scissors_window.geometry("300x200")
    rock_paper_scissors_window.configure(bg="#f39c12")  # Updated background color

    # Function to play the Rock, Paper, Scissors game
    def play_game(player_choice):
        choices = ["rock", "paper", "scissors"]
        computer_choice = random.choice(choices)

        result = ""
        if player_choice == computer_choice:
            result = "It's a tie!"
        elif (
            (player_choice == "rock" and computer_choice == "scissors") or
            (player_choice == "paper" and computer_choice == "rock") or
            (player_choice == "scissors" and computer_choice == "paper")
        ):
            result = "You won!"
        else:
            result = "Computer won!"

        messagebox.showinfo("Result", f"You chose {player_choice}\nComputer chose {computer_choice}\n{result}")

        # Close the Rock, Paper, Scissors window after the game
        rock_paper_scissors_window.destroy()
        window.deiconify()

    # Create buttons for Rock, Paper, Scissors
    button_rock = tk.Button(rock_paper_scissors_window, text="Rock", command=lambda: play_game("rock"), font=('Arial', 12, 'bold'), bg='#3498db', fg='#fff', padx=10, pady=5, borderwidth=2, relief='ridge')  # Updated button color
    button_rock.pack(pady=10)

    button_paper = tk.Button(rock_paper_scissors_window, text="Paper", command=lambda: play_game("paper"), font=('Arial', 12, 'bold'), bg='#3498db', fg='#fff', padx=10, pady=5, borderwidth=2, relief='ridge')  # Updated button color
    button_paper.pack(pady=10)

    button_scissors = tk.Button(rock_paper_scissors_window, text="Scissors", command=lambda: play_game("scissors"), font=('Arial', 12, 'bold'), bg='#3498db', fg='#fff', padx=10, pady=5, borderwidth=2, relief='ridge')  # Updated button color
    button_scissors.pack(pady=10)

    # Function to close the Rock, Paper, Scissors window
    def close_rps_window():
        rock_paper_scissors_window.destroy()
        window.deiconify()

    button_close = tk.Button(rock_paper_scissors_window, text="Close", command=close_rps_window, font=('Arial', 12, 'bold'), bg='#e74c3c', fg='#fff', padx=10, pady=5, borderwidth=2, relief='ridge')  # Updated button color
    button_close.pack(pady=10)

# Create the main window
window = tk.Tk()
window.title("Game Book")
window.geometry("300x300")
window.configure(bg="#2c3e50")  # Updated background color

# Set window background color
window.configure(bg="#2c3e50")

# Create a custom font for the label
label_font = font.Font(family="Arial", size=24, weight="bold")  # Updated font family

# Create a label with custom font
label = tk.Label(window, text="Game Book", font=label_font, fg="#fff", bg="#2c3e50")  # Updated font and color
label.pack(pady=20)

# Create buttons with different styles
button_style = {'font': ('Arial', 14, 'bold'), 'bg': '#3498db', 'fg': '#fff', 'padx': 20, 'pady': 10, 'borderwidth': 2, 'relief': 'ridge'}  # Updated button color

button_guessing = tk.Button(window, text="Number Guessing", command=open_number_guessing, **button_style)
button_guessing.pack(pady=10)

button_tic_tac_toe = tk.Button(window, text="Tic Tac Toe", command=open_tic_tac_toe, **button_style)
button_tic_tac_toe.pack(pady=10)

button_rock_paper_scissors = tk.Button(window, text="Rock, Paper, Scissors", command=open_rock_paper_scissors, **button_style)
button_rock_paper_scissors.pack(pady=10)

window.mainloop()
