import pyttsx3
import speech_recognition
import requests
from bs4 import BeautifulSoup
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
        password_attempt = take_command()
        if password_attempt == get_password():
            print("WELCOME SIR! PLEASE SAY [WAKE UP] TO LOAD ME UP")
            return True
        else:
            print("Incorrect password. Try Again.")
    print("Maximum attempts reached. Exiting.")
    return False

# Function to speak
def speak(audio):
    engine.say(audio)
    engine.runAndWait()

# Function for calculator
def calculator():
    while True:
        print('Enter the first number...')
        num1 = (speak("Enter the 1st Number: "))
        if float(num1):
              pass 
        else:
              speak('please enter a valid number')
              return
        print(num1)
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
# Function to take voice command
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

# Main code
if __name__ == "__main__":
    if not authenticate():
        exit()

    engine = pyttsx3.init("sapi5")
    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[0].id)
    rate = engine.setProperty("rate", 50)

    symbolslist = ["Add", "Subtract", "Multiply", "Divide"]

    while True:
        query = take_command().lower()

        if "wake up" in query or "make up" in query or "makeup" in query or "main kab Jarvis" or "main kab jar" or "wakeup":
             from GreetMe import greetMe
             greetMe()
        while True:
         query = take_command().lower()
         
         if "calculate" in query:
            query = query.replace("calculate", "")
            calculator()

         elif "take printout" in query:
            speak("How many copies do you want")
            copy = take_command().lower()
            speak("Taking printout in 5 seconds")
            speak("5")
            time.sleep(0.9)
            speak("4")
            time.sleep(0.9)
            speak("3")
            time.sleep(0.9)
            speak("2")
            time.sleep(0.9)
            speak("1")
            time.sleep(0.9)
            pyautogui.hotkey("ctrl", "p")
            time.sleep(2.5)
            pyautogui.press("tab")
            time.sleep(0.5)
            pyautogui.press("tab")
            time.sleep(0.5)
            pyautogui.press("tab")
            time.sleep(0.5)
            pyautogui.press("tab")
            time.sleep(0.5)
            pyautogui.press("tab")
            time.sleep(0.5)
            pyautogui.press("tab")
            time.sleep(0.5)
            pyautogui.press("tab")
            time.sleep(0.5)
            pyautogui.write(copy)
            pyautogui.press("tab")
            time.sleep(0.5)
            pyautogui.press("tab")
            time.sleep(0.5)
            pyautogui.press("tab")
            time.sleep(0.5)
            pyautogui.press("tab")
            time.sleep(0.5)          
            pyautogui.press("enter")
            speak("Printout Taken!")

         elif "who are you" in query:
            speak("Hi! My name is Jarvis, short for 'Just a rather very intellegent system'. I was made by Gauransh Aggarwal in 20 days. I work on a ANI version. Gauransh Aggarwal got inspiration to make me from a fictional character Jarvis from a movie "'Iron Man'" ")
            print("Hi! My name is Jarvis, short for 'Just a rather very intellegent system'. I was made by Gauransh Aggarwal in 20 days. I work on a ANI version. Gauransh Aggarwal got inspiration to make me from a fictional character Jarvis from a movie "'Iron Man'" ")

         elif "type" in query:
               query = query.replace("type","") 
               query = query.replace("jarvis","")
               pyautogui.write(query)

         elif "open notepad" in query:
               os.system("start C:\\Windows\\notepad.exe")


         #elif "create a presentation" in query:
            #from gptpresentation import popai
            #popai()

         elif "play songs from my spotify" in query:
               os.startfile("Spotify clone\\index.html")
               speak("your own spotify opened, sir.")

         elif "hello" in query:
                    speak("Hello sir, how are you ?")

         elif "i am fine" in query:
                    speak("that's great, sir")

         elif "how are you" in query:
          speak("Perfect, sir")

         elif "thank you" in query:
                      speak("you are welcome, sir")

         elif "youtube" in query:
                    from SearchNow import searchYoutube
                    searchYoutube(query)
         elif "wikipedia" in query:
                    from SearchNow import searchWikipedia
                    searchWikipedia(query)

         elif "temperature" in query:
                    search = "temperature in hisar"
                    url = f"https://www.google.com/search?q={search}"
                    r  = requests.get(url)
                    data = BeautifulSoup(r.text,"html.parser")
                    temp = data.find("div", class_ = "BNeawe").text
                    speak(f"current{search} is {temp}")

         elif "weather" in query:
                 search = "weather in delhi"
                 url = str(f"https://www.google.com/search?q={search}")
                 r  = requests.get(url)
                 data = BeautifulSoup(r.text,"html.parser")
                 temp = data.find("div", class_ = "BNeawe").text
                 speak(f"current{search} is {temp}")

         elif "the time" in query:
                    strTime = datetime.datetime.now().strftime("%H:%M")    
                    speak(f"Sir, the time is {strTime}")

         elif "open" in query:
                    from Dictapp import openappweb
                    openappweb(query)
         elif "close" in query:
                    from Dictapp import closeappweb
                    closeappweb(query)

         elif "set an alarm" in query:
                    alarm = any
                    print("input time example:- 10 and 10 and 10")
                    speak("Set the time")
                    a = input("Please tell the time :- ")
                    alarm(a)
                    speak("Done,sir")

         elif "remember that" in query:
                    rememberMessage = query.replace("remember that","")
                    rememberMessage = query.replace("jarvis","")
                    speak("You told me to "+rememberMessage)
                    remember = open("Remember.txt","a")
                    remember.write(rememberMessage)
                    remember.close()

         elif "what do you remember" in query:
                    remember = open("Remember.txt","r")
                    speak("You told me to " + remember.read())

         elif "take a note" in query:
               notes = query.replace("take note","") 
               notes = query.replace("jarvis","") 
               speak(f"You told me to take a note that {notes}")
               note = open("notes.txt","a")
               note.write(notes)
               note.close()

         elif "do you have any notes" in query:
            try:
               note = open("notes.txt","r")
               speak(f"You told me to :- {note.read()}")
            except Exception as e:
                  speak("No speakable output") 

         elif "calculate" in query:
                    query = query.replace("calculate", "")
                    calculator()

         elif "send message whatsapp" in query:
                    from Whatsapp import sendMessage
                    sendMessage()

         elif "call" in query:
               from Whatsapp import Call
               Call()

         elif "shutdown the system" in query:
                    speak("Are You sure you want to shutdown speak yes or no")
                    query = take_command().lower()
                    if query == "yes":
                     pyautogui.press("super")
                     pyautogui.press('tab')
                     time.sleep(0.1)
                     pyautogui.press('tab')
                     time.sleep(0.1)
                     pyautogui.press('tab')
                     pyautogui.press('tab')
                     time.sleep(0.1)
                     pyautogui.press('tab')
                     time.sleep(0.1)
                     pyautogui.press("right")
                     time.sleep(0.1)
                     pyautogui.press("enter")
                     time.sleep(0.1)
                     pyautogui.press("down")
                     time.sleep(0.1)
                     pyautogui.press("down")
                     time.sleep(0.1)
                     pyautogui.press("enter")
                     time.sleep(0.1)
                    if query != "yes":
                      pass

         elif "change password" in query:
                 speak("What's the new password")
                 query = take_command().lower()
                 new_password = open("password.txt","w")
                 new_password.write(query)
                 new_password.close()
                 speak("Done sir")
                 speak(f"Your new password is{query}")

         elif "schedule my day" in query:
                    tasks = [] #Empty list 
                    speak("Do you want to clear old tasks (Plz speak YES or NO)")
                    query = take_command().lower()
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
            speak(content)
            
         elif "play Rock paper scissors" in query:
                     from rockpaper import game_play
                     game_play()

         elif "take screenshort in 5 seconds" in query:
             print(str("Taking screenshot in 5 seconds")) 
             speak("5")
             time.sleep(0.9)
             speak("4")
             time.sleep(0.9)
             speak("3")
             time.sleep(0.9)
             speak("2")
             time.sleep(0.9)
             speak("1")
             time.sleep(0.9)
             pyautogui.keyDown('super')
             pyautogui.hotkey('printscreen')
             pyautogui.keyUp('super')

         elif "click my photo" in query:
                     speak("Okay sir, please wait a moment")
                     pyautogui.press("super")
                     time.sleep(0.6)
                     pyautogui.typewrite("camera")
                     pyautogui.press("enter")
                     speak("Waiting for camera to be opened")
                     pyautogui.sleep(3.5)
                     speak("Smile Sir!")
                     time.sleep(0.5)
                     pyautogui.press("enter")
                     pyautogui.keyDown("alt")
                     pyautogui.keyDown("fn")
                     pyautogui.press("f4")
                     pyautogui.keyUp("fn")
                     pyautogui.keyUp("alt")

         elif "send message to telegram" in query:
              from telegramsendmsg import telemsg
              telemsg()

         elif "birthday" in query:
               speak("What is the name of the birthday boy or girl?")
               name = take_command().lower()
               if name == "brother":
                speak("According to me Hriday is your brother")
                print(f"Give this message from me to {name}. Happy Birthday Bhondu! Wishing you a super-duper, mega-awesome, extra-fantastic birthday to you. May your day be filled with silly jokes, funny faces, and endless laughter.")
                speak(f"Give this message from me to {name}. Happy Birthday Bhondu! Wishing you a super-duper, mega-awesome, extra-fantastic birthday to you. May your day be filled with silly jokes, funny faces, and endless laughter.")
                from Dictapp import openappweb
                birth = "https://www.youtube.com/shorts/KZe8ems938E"
                webbrowser.open(f"{birth}")
                time.sleep(1.5)
                pyautogui.press("k")
                pyautogui.hotkey("alt"+"tab")
               if name == "me" or "mine":
                print(f"Happy Birthday to you! Wishing you a super-duper, mega-awesome, extra-fantastic birthday to you. May your day be filled with silly jokes, funny faces, and endless laughter.")
                speak(f"Happy Birthday to you! Wishing you a super-duper, mega-awesome, extra-fantastic birthday to you. May your day be filled with silly jokes, funny faces, and endless laughter.")

               else:
                print(f"Give this message from me to {name}. Happy Birthday {name}! Wishing you a super-duper, mega-awesome, extra-fantastic birthday to you. May your day be filled with silly jokes, funny faces, and endless laughter.")
                speak(f"Give this message from me to {name}. Happy Birthday {name}! Wishing you a super-duper, mega-awesome, extra-fantastic birthday to you. May your day be filled with silly jokes, funny faces, and endless laughter.")

         #elif "mean by" in query:
               #Dict()

         elif "pause" in query:
                    pyautogui.press("k")
                    speak("video paused")
         elif "play" in query:
                    pyautogui.press("k")
                    speak("video played")
         elif "mute" in query:
                    pyautogui.press("volumemute")
                    speak("video muted")

         elif "volume up" in query:
                    from keyboard import volumeup
                    speak("Turning volume up,sir")
                    volumeup()
         elif "volume down" in query:
                    from keyboard import volumedown
                    speak("Turning volume down, sir")
                    volumedown()
         elif "finally sleep" in query:
                    speak("Going to sleep,sir")
                    exit()
         