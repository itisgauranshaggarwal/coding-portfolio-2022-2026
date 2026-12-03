# --------------- All Imports --------------- #

from tkinter import *
import webbrowser
import random
from tkinter import messagebox
from time import strftime
from tkinter import scrolledtext
from tkinter import filedialog

# --------------------------- All Functions --------------------------- #

# Youtube
def open_youtube():
    webbrowser.open("https://www.youtube.com")

# Rock Paper Scissor Game
def open_rock_paper_scissors():

    # Create a new window for the Rock, Paper, Scissors game
    rock_paper_scissors_window = Toplevel(root)
    rock_paper_scissors_window.title("Rock, Paper, Scissors Game")
    rock_paper_scissors_window.geometry("300x200")
    rock_paper_scissors_window.configure(bg="#f39c12")  # Updated background color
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

    # Create buttons for Rock, Paper, Scissors
    button_rock = Button(rock_paper_scissors_window, text="Rock", command=lambda: play_game("rock"), font=('Arial', 12, 'bold'), bg='#3498db', fg='#fff', padx=10, pady=5, borderwidth=2, relief='ridge')  # Updated button color
    button_rock.pack(pady=10)

    button_paper = Button(rock_paper_scissors_window, text="Paper", command=lambda: play_game("paper"), font=('Arial', 12, 'bold'), bg='#3498db', fg='#fff', padx=10, pady=5, borderwidth=2, relief='ridge')  # Updated button color
    button_paper.pack(pady=10)

    button_scissors = Button(rock_paper_scissors_window, text="Scissors", command=lambda: play_game("scissors"), font=('Arial', 12, 'bold'), bg='#3498db', fg='#fff', padx=10, pady=5, borderwidth=2, relief='ridge')  # Updated button color
    button_scissors.pack(pady=10)

    # Function to close the Rock, Paper, Scissors window
    def close_rps_window():
        rock_paper_scissors_window.destroy()

    button_close = Button(rock_paper_scissors_window, text="Close", command=close_rps_window, font=('Arial', 12, 'bold'), bg='#e74c3c', fg='#fff', padx=10, pady=5, borderwidth=2, relief='ridge')  # Updated button color
    button_close.pack(pady=10)
    
# Calculator
def calccu():
    pass

# Wikipedia
def wiki():
    import wikipedia
    def search_wikipedia():
        query = entry.get()
        try:
            query = query.replace("what are", "")
            query = query.replace("what is", "")
            query = query.replace("who are", "")
            query = query.replace("who is", "")
            result = wikipedia.summary(query, sentences=5)
            text.delete(1.0, END)  # Clear previous results
            text.insert(END, result)
        except wikipedia.exceptions.DisambiguationError as e:
            text.delete(1.0, END)
            text.insert(END, "Error: Your query is ambiguous. Please provide more specific details.")
        except wikipedia.exceptions.PageError as e:
            text.delete(1.0, END)
            text.insert(END, "Error: Your query is not in my database.")
        except Exception as e:
            text.delete(1.0, END)
            text.insert(END, f"Error: {e}\nCheck your network connection and try again.")

    # Create the wiki window
    window = Tk()
    window.title("Wikipedia Search")

    # Create and place widgets
    label = Label(window, text="Enter your query:")
    label.pack(pady=10)

    entry = Entry(window, width=50)
    entry.pack(pady=10)

    search_button = Button(window, text="Search", command=search_wikipedia)
    search_button.pack(pady=10)

    text = scrolledtext.ScrolledText(window, width=80, height=10, wrap=WORD)
    text.pack(pady=10)

    # Run the Tkinter event loop
    window.mainloop()

# Notepad
def note():
    root=Tk()
    root.geometry('600x600')
    root.title('Notepad')
    root.config(bg='lightblue')
    root.resizable(False,False)

    def save():
        open_file = filedialog.asksaveasfile(mode='w',defaultextension='.txt')
        if open_file is None:
            return
        text=str(entry.get(1.0,END))
        open_file.write(text)
        open_file.close()

    def open_():
        file=filedialog.askopenfile(mode='r', filetype=[('text files','*.txt')])
        if file is not None:
            content=file.read()
        entry.insert(INSERT,content,)


    b1=Button(root,width='20',height='2',bg='#fff',text='save file',command=save).place(x=100,y=5)
    b2=Button(root,width='20',height='2',bg='#fff',text='open file',command=open_).place(x=300,y=5)

    entry = Text(root,height='33',width='72',wrap=WORD)
    entry.place(x=10,y=60)

    root.mainloop()
     
# Upper Label
def upp():
    roo=Tk()
    roo.geometry('200x200')
    roo.title('Set')
    roo.config(bg='lightblue')
    roo.resizable(False,False)
    roo.mainloop()


# --------------------------- Main Window --------------------------- #

# --- Main Window --- #
root = Tk()
root.title('iPhone Ultra Pro Max++')
root.geometry('490x900')
root.resizable(False,False)

# --- Load Time at the top left corner --- #
from time import strftime
def my_time():
    time_string=strftime('%H:%M:%S ')
    l1.config(text=time_string)
    l1.after(100,my_time)
my_font=('times',14,'bold')
l1=Label(root,font=my_font,bg='yellow')
l1.place(x=10,y=5)
my_time()

# --- Load Label --- #
Main_Label = Label(root, text='iPhone', font=('Helvetica', 56, 'bold'))
Main_Label.place(x=130, y=20)

# --- Load Upper Icon --- #
upper_icon = Button(root, text='ooo', command=upp)
upper_icon.place(x=440,y=5)

# --- Load YouTube --- #
youtube_icon = PhotoImage(file="Project 20- Mobile Phone with Tkinter\\Images\\youtube.png")
youtube_button = Button(root, image=youtube_icon, command=open_youtube, height=80, width=80, pady=10)
youtube_button.place(x=20, y=110)

# --- Load rock_paper_scissors game --- #
rock_icon = PhotoImage(file="Project 20- Mobile Phone with Tkinter\\Images\\rock-paper-scissor-game.png")
rock_paper_scissors = Button(root, image=rock_icon, command=open_rock_paper_scissors, height=80, width=80, pady=10)
rock_paper_scissors.place(x=135, y=110)

# --- Load Calculaor --- #
calc_icon = PhotoImage(file='Project 20- Mobile Phone with Tkinter\\Images\\Calc_icon.png')
calc_app = Button(root, image=calc_icon, command=calccu, height=80, width=80, pady=10)
calc_app.place(x=250, y=110)

# -- Load Google --- #
google_icon = PhotoImage(file='Project 20- Mobile Phone with Tkinter\\Images\\wiki_icon.png')
google = Button(root, image=google_icon, command=wiki, height=80, width=80, pady=10)
google.place(x=360, y=110)

# -- Load Notepad --- #
notepad_icon = PhotoImage(file='Project 20- Mobile Phone with Tkinter\\Images\\note_icon.png')
notepad = Button(root, image=notepad_icon, command=note, height=80, width=80, pady=10)
notepad.place(x=20, y=220)


# --- Loop For Window to run --- #
root.mainloop()