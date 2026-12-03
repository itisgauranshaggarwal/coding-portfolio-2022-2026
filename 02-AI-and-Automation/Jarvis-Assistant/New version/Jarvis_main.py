import wikipedia
import datetime
import pyautogui
import time
from plyer import notification
import os
import webbrowser 

# Function to get the password from the file
def get_password():
    with open("password.txt", "r") as pw_file:
        return pw_file.read().strip()
    
# Function for password authentication
def authenticate():
    for _ in range(3):
        password_attempt = input("Enter Password to open Jarvis: ")
        if password_attempt == get_password():
            print("WELCOME SIR! PLEASE SAY [WAKE UP] TO LOAD ME UP")
            return True
        else:
            print("Incorrect password. Try Again.")
    print("Maximum attempts reached. Exiting.")
    return False

def calculator():
    symbolslist = ["Add", "Subtract", "Multiply", "Divide"]

    while True:
        num1 = float(input("Enter the 1st Number: "))
        num2 = float(input("Enter the 2nd Number: "))
        
        symbol = input("Enter the operation (Add, Subtract, Multiply, Divide): ")

        if symbol not in symbolslist:
            print("Invalid operation entered. Exiting.")
            break

        if symbol == "Add":
            ans = num1 + num2
            print(num1, " + ", num2, " = ", ans)
        elif symbol == "Subtract":
            ans = num1 - num2
            print(num1, " - ", num2, " = ", ans)
        elif symbol == "Multiply":
            ans = num1 * num2
            print(num1, " * ", num2, " = ", ans)
        elif symbol == "Divide":
            if num2 != 0:
                ans = num1 / num2
                print(num1, " / ", num2, " = ", ans)
            else:
                print("Cannot divide by zero!")

        another_calculation = input("Do you want to perform another calculation? (yes/no): ")
        if another_calculation.lower() != "yes":
            print("Exiting the calculator.")
            break


if __name__ == "__main__":
    if not authenticate():
        exit()

    while True:
        query = input("Enter your query:- ").lower()

        if "wake up" in query:
            print("Always there for you, Sir\n")

        elif "hello" in query:
            print("Hello Sir, How are you?\n")

        elif "i am fine" in query:
            print("That is great to hear, Sir.\n")

        elif "how are you" in query:
            print("I am fine, Sir.\n")

        elif "search" in query:
            query = query.replace("search","")
            url = "https://www.google.com/search?q="
            webbrowser.open(f"{url}{query}")

        elif "search wiki" in query:
         try:
            query = query.replace("search","")
            wiki = wikipedia.summary(query,"")
            print(f"Answer: {wiki}\n")
         except Exception as e:
             print("No information about this topic.")

        elif "search youtube" in query:
            query = query.replace("search","")
            query = query.replace("youtube","")
            query = query.replace(" ","")
            se = f"https://www.youtube.com/results?search_query={query}"
            webbrowser.open(se)
            print(f"{query} opened on youtube\n")

        elif "telegram" in query:
            from Telegram import telemsg
            telemsg()

        elif "whatsapp" in query:
            from Whatsapp import sendMessage
            sendMessage()

        elif "make a call" in query:
            from Whatsapp import Call
            Call()

        elif "the time" in query:
                    strTime = datetime.datetime.now().strftime("%H:%M")    
                    print(f"Sir, the time is {strTime}")

        elif "remember that" in query:
                    rememberMessage = query.replace("remember that","")
                    rememberMessage = query.replace("jarvis","")
                    print("You told me to "+rememberMessage)
                    remember = open("Remember.txt","a")
                    remember.write(rememberMessage)
                    remember.close()

        elif "what do you remember" in query:
                    remember = open("Remember.txt","r")
                    print("You told me to " + remember.read())

        elif "take a note" in query:
               notes = query.replace("take a note","") 
               notes = query.replace("jarvis","") 
               print(f"You told me to take a note that {notes}")
               note = open("notes.txt","a")
               note.write(notes)
               note.close()

        elif "do you have any notes" in query:
            try:
               note = open("notes.txt","r")
               print(f"You told me to :- {note.read()}")
            except Exception as e:
                  print("No speakable output")

        elif "calculate" in query:
                    query = query.replace("calculate", "")
                    calculator()

        elif "change password" in query:
                 new_pwd = input("What's the new password:- ")
                 new_password = open("password.txt","w")
                 new_password.write(new_pwd)
                 new_password.close()
                 print("Done sir")
                 print(f"Your new password is{query}")

        elif "schedule my day" in query:
                    tasks = [] #Empty list 
                    query = input("Do you want to clear old tasks (Plz speak YES or NO)")
                    if "yes" in query:
                        file = open("tasks.txt","w")
                        file.write(f"")
                        file.close()
                        no_tasks = int(input("Enter the no. of tasks :- "))
                        i = 0
                        for i in range(no_tasks):
                            tasks.append(input("Enter the task :- "))
                            file = open("tasks.txt","a")
                            file.write(f"{i}. {tasks[i]}\n")
                            file.close()
                    elif "no" in query:
                        i = 0
                        no_tasks = int(input("Enter the no. of tasks :- "))
                        for i in range(no_tasks):
                            tasks.append(input("Enter the task :- "))
                            file = open("tasks.txt","a")
                            file.write(f"{i}. {tasks[i]}\n")
                            file.close()

        elif "show my schedule" in query:
            file = open("tasks.txt","r")
            content = file.read()
            file.close()
            print(content)

        elif "play Rock paper scissors" in query:
                     from rockpaper import game_play
                     game_play()

        elif "take screenshort in 5 seconds" in query:
             print(str("Taking screenshot in 5 seconds")) 
             print("5")
             time.sleep(0.9)
             print("4")
             time.sleep(0.9)
             print("3")
             time.sleep(0.9)
             print("2")
             time.sleep(0.9)
             print("1")
             time.sleep(0.9)
             pyautogui.keyDown('super')
             pyautogui.hotkey('printscreen')
             pyautogui.keyUp('super')

        elif "click my photo" in query:
                     print("Okay sir, please wait a moment")
                     pyautogui.press("super")
                     time.sleep(0.6)
                     pyautogui.typewrite("camera")
                     pyautogui.press("enter")
                     print("Waiting for camera to be opened")
                     pyautogui.sleep(3.5)
                     print("Smile Sir!")
                     time.sleep(0.5)
                     pyautogui.press("enter")
                     pyautogui.keyDown("alt")
                     pyautogui.keyDown("fn")
                     pyautogui.press("f4")
                     pyautogui.keyUp("fn")
                     pyautogui.keyUp("alt")

        elif "birthday" in query:
               name = input("What is the name of the birthday boy or girl?: ")
               if name == "brother":
                print("According to me Hriday is your brother\n")
                print(f"Give this message from me to {name}. Happy Birthday Bhondu! Wishing you a super-duper, mega-awesome, extra-fantastic birthday to you. May your day be filled with silly jokes, funny faces, and endless laughter.")
                birth = "https://www.youtube.com/shorts/KZe8ems938E"
                webbrowser.open(f"{birth}")
                time.sleep(1.5)
                pyautogui.press("k")
                pyautogui.hotkey("alt"+"tab")
               if name == "me" or "mine":
                print(f"Happy Birthday to you! Wishing you a super-duper, mega-awesome, extra-fantastic birthday to you. May your day be filled with silly jokes, funny faces, and endless laughter.")
               else:
                print(f"Give this message from me to {name}. Happy Birthday {name}! Wishing you a super-duper, mega-awesome, extra-fantastic birthday to you. May your day be filled with silly jokes, funny faces, and endless laughter.")

        elif "open" and ".com" or ".in" or ".org" in query:
             query = query.replace("","")
             query = query.replace("jarvis","")
             query = query.replace("open","")
             webbrowser.open("query")
            

        elif "open" in query:
            query = query.replace("open","")
            pyautogui.press("super")
            pyautogui.write(query)
            pyautogui.press("enter")
            print(f"{query} opened!\n")

        elif "exit" in query:
             exit()

        