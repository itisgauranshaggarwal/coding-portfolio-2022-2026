import random

def game_play():
 choices = ["rock", 'paper', 'scissors']

 Player_Name = input("Enter your Player Name: ")

 while True:
    player = None

    while player not in choices:
        play = any
        play12 = input("Sir, Rock, paper or scissors?")

    computer = random.choice(choices)

    print(Player_Name, " chose:", player)
    print("I chose:", computer)

    if player == computer:
        print("It is a tie!!!!")

    elif player == "rock":
        if computer == "paper":
            print("I won!!!")
        else:
            print(Player_Name, " won!")
            

    elif player == "paper":
        if computer == "rock":
            print(Player_Name, " won!")
        else:
            print("I won!!!")
            

    elif player == "scissors":
        if computer == "paper":
            print(Player_Name, " Won!!!")
        else:
            print("I won!!!")

    play = input("sir Want to play 1 more match or not?: ")
    

    if play != "yes":
        print(f"Good Bye {Player_Name}! Exiting Rock, Paper Scissors Game.")
        break

