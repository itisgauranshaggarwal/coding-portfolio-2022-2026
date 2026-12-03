import pyttsx3
import speech_recognition
from plyer import notification
import random

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
rate = engine.setProperty("rate", 50)

def take_command():
    r = speech_recognition.Recognizer()
    with speech_recognition.Microphone() as source:
        print("Listening.....")
        r.pause_threshold = 1
        r.energy_threshold = 100
        audio = r.listen(source, 0, 4)

    try:
        print("Understanding..")
        query = r.recognize_google(audio, language='en-in')
        print(f"You Said: {query}\n")
    except Exception as e:
        print("Say that again")
        return "None"
    return query


def game_play():
 choices = ["rock", 'paper', 'scissors']

 speak("Tell Your Player Name, Sir ")
 Player_Name = take_command().lower()

 while True:
    player = None

    while player not in choices:
        play = any
        play12 = speak("Sir, Rock, paper or scissors?")
        player = take_command().lower()

    computer = random.choice(choices)

    print(Player_Name, " chose:", player)
    print("I chose:", computer)

    if player == computer:
        print("It is a tie!!!!")
        speak("It is a tie!!!!")

    elif player == "rock":
        if computer == "paper":
            print("I won!!!")
            speak("I won!!!")
        else:
            print(Player_Name, " won!")
            speak(Player_Name, " won!")
            

    elif player == "paper":
        if computer == "rock":
            print(Player_Name, " won!")
            speak(Player_Name, " won!")
        else:
            print("I won!!!")
            speak("I Won!")
            

    elif player == "scissors":
        if computer == "paper":
            print(Player_Name, " Won!!!")
            speak(Player_Name, " won!")
        else:
            print("I won!!!")
            speak("I won!")

    play = speak("sir Want to play 1 more match or not? ")
    play = take_command().lower()
    

    if play != "yes":
        speak(f"Good Bye {Player_Name}! Exiting Rock, Paper Scissors Game.")
        break

