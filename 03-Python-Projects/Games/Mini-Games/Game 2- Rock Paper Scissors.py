import random
def rock():
 choices = ["rock", 'paper', 'scissors']

 Player_Name = input("Enter Your Player Name: ")

 while True:
    player = None

    while player not in choices:
        player = input("Rock, Paper, or Scissors?: ").lower()

    computer = random.choice(choices)

    print(Player_Name, " chose:", player)
    print("Computer chose:", computer)

    if player == computer:
        print("It is a tie!!!!")

    elif player == "rock":
        if computer == "paper":
            print("Computer won!!!")
        else:
            print(Player_Name, " won!")

    elif player == "paper":
        if computer == "rock":
            print(Player_Name, " won!")
        else:
            print("Computer won!!!")

    elif player == "scissors":
        if computer == "paper":
            print(Player_Name, " Won!!!")
        else:
            print("Computer won!!!")

    play = input("Want to play 1 more match? (Yes/No): ").lower()

    if play != "yes":
        print("Good Bye!")
        break

rock()