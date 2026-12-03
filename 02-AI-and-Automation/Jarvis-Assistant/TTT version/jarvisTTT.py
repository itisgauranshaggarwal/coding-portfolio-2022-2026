# Import necessary libraries
import webbrowser
import urllib.parse
import time
import datetime
import pyautogui
import wikipedia
import pywhatkit 
import datetime
import webbrowser
from time import sleep
import requests
from datetime import timedelta
from datetime import datetime
from plyer import notification
import random

# ------------------------------------------------------------------------------------------------------------------

def telemsg():
 print("What message to send: \n")
 qury = input("Enter the message:- ")
 pyautogui.press("super")
 time.sleep(1)
 pyautogui.write("telegram")
 pyautogui.press("enter")
 time.sleep(7)
 pyautogui.moveTo(30,175)
 pyautogui.leftClick()
 time.sleep(1)
 pyautogui.moveTo(200,50)
 pyautogui.leftClick()
 time.sleep(0.9)
 pyautogui.write("Saved Messages")
 time.sleep(0.9)
 pyautogui.moveTo(300,100)
 pyautogui.leftClick()
 time.sleep(0.9)
 pyautogui.moveTo(1000,1010)
 pyautogui.leftClick()
 pyautogui.write(qury)
 pyautogui.press("enter")
 pyautogui.hotkey("alt","f4")
 print("message sent, sir.")

# ----------------------------------------------------------------------------------------------------------------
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
        print("Good Bye! Exiting Rock, Paper Scissor Game.")
        break


# ----------------------------------------------------------------------------------------------------------------

symbolslist = ["Add", "Subtract", "Multiply", "Divide"]
page = None

def calculator():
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

# ----------------------------------------------------------------------------------------------------------------

def get_wikipedia_summary(query):
 page = wikipedia.page(query)
 print(page.title)
 print(page.summary)
# ----------------------------------------------------------------------------------------------------------------
update = int((datetime.now()+timedelta(minutes= 2)).strftime("%M"))
strTime = int((datetime.now()+timedelta(minutes = 2)).strftime("%M"))
# ----------------------------------------------------------------------------------------------------------------
def process_query(query):
    
    if "show commands" in query or "list commands" in query:
        print("\nCommand                                   Use\n"
              "------------------                 -------------------------\n"
              "show commands                      Shows this list of commands\n"
              "take photo                         takes a selfie\n"
              "open <app/web>                     Opens any app or website you say\n"
              "remember that <remembering txt>    Remembers the text you said to remember\n "
              "what you remember                  prints the remembered text\n"
              "play songs                         plays my playlist\n"
              "search wiki <query>                searches wiki for your query\n"
              "hi,how are you,etc.                normal conversation with AI\n"
              "screenshot in 5s                   takes screenshot in 5 seconds\n"
              "calcuate                           calculates 2 numbers you provide\n"
              "time now                           tells time\n"
              "ipl score                          tells live ipl score\n"
              "change my pass                     helps to change password\n"
              "schedule                           asks to add daily tasks\n"
              "lets play game                     opens game tab to play game with computer.\n"
              "how,who,etc.                       to get a detailed para about someone/something\n")
    
    
    
    elif "take photo" in query:
        print("Taking photo in 5 seconds! Hurry Up!")
        time.sleep(0.5)
        pyautogui.press("super")
        time.sleep(0.5)
        pyautogui.typewrite("camera")
        pyautogui.press("enter")
        pyautogui.sleep(5)
        print("SMILE")
        pyautogui.press("enter")
        print("Photo taken!")
        pyautogui.keyDown("alt")
        pyautogui.press("f4")
        pyautogui.keyUp("alt")
        print("Welcome back after photo shooting sir.")

    
    elif "open" in query: 
        query = query.replace("open","")
        pyautogui.press("super")
        pyautogui.typewrite(query)
        pyautogui.sleep(2)
        pyautogui.press("enter") 

    elif "take printout" in query:
            print("How many copies do you want")
            copy = int(input(":- "))
            if 0 <= copy <=100:
                print("Taking printout in 5 seconds")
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
                print("Printout Taken!")
            else:
                print("Enter a number between 0 and 100:- ")
                return copy
            
    elif "temperature" in query:
                    search = "temperature in delhi"
                    url = f"https://www.google.com/search?q={search}"
                    r  = requests.get(url)
                    data = BeautifulSoup(r.text,"html.parser")
                    temp = data.find("div", class_ = "BNeawe").text
                    print(f"current{search} is {temp}")

    elif "weather" in query:
                 search = "weather in delhi"
                 url = str(f"https://www.google.com/search?q={search}")
                 r  = requests.get(url)
                 data = BeautifulSoup(r.text,"html.parser")
                 temp = data.find("div", class_ = "BNeawe").text
                 print(f"current{search} is {temp}")


        
    elif "remember that" in query:
        rememberMessage = query.replace("remember that","")
        print("You told me to remember:- "+rememberMessage)
        remember = open("Remember.txt","a")
        remember.write(rememberMessage)
        remember.close()

    elif "what you remember" in query:
        remember = open("Remember.txt","r")
        print("You told me to remember that" + remember.read())
 
    elif "play songs" in query:
        print("playing your favourite songs! There may be some ads in between. Sorry for that!")
        webbrowser.open("https://www.youtube.com/watch?v=2IlzAP9ibT0&list=PLT6PV0ED-7QgffEprudb1Oj09KK5KNZJV")
        time.sleep(5)
        pyautogui.keyDown("alt")
        pyautogui.press('tab')
        pyautogui.keyUp("alt")

    elif "search wiki" in query:
        try:
         query = query.replace("wiki", "")
         query = query.replace("search", "")
         print("Wiki says that:-\n")
         get_wikipedia_summary(query)
        except Exception:
         print("No page Found! try something else!")

#-@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@-

    elif "hello" in query or "hi" in query:
        print("Hello sir, how are you ?")

    elif "i am fine" in query:
        print("that's great, sir")

    elif "how are you" in query:
     print("Perfect, sir")

    elif "thank you" in query:
     print("you are welcome, sir")

    elif "who are you" in query:
        print("Hi User! I am Maruti, a virtual assisstant created by Gauransh Aggarwal who made me with getting and inspiration from a fictional movie character Jarvis of Iron Man. I can perform some simple task with your command. If you want to see what I can do, type list commands in input box.") 

#-@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@-
     
    elif "screenshot in 5s" in query:
        print("Taking screenshot in 5 seconds") 
        time.sleep(5)
        pyautogui.keyDown('super')
        pyautogui.hotkey('printscreen')
        pyautogui.keyUp('super')

    elif "calculate" in query:
        query = query.replace("calculate", "")
        calculator()

    elif "time now" in query:
        strTime = datetime.datetime.now().strftime("%H:%M")    
        print(f"Sir, the time is {strTime}")

    elif "ipl score" in query:
        from plyer import notification  #pip install plyer
        import requests #pip install requests
        from bs4 import BeautifulSoup #pip install bs4
        url = "https://www.cricbuzz.com/"
        page = requests.get(url)
        soup = BeautifulSoup(page.text,"html.parser")
        team1 = soup.find_all(class_ = "cb-ovr-flo cb-hmscg-tm-nm")[1].get_text()
        team2 = soup.find_all(class_ = "cb-ovr-flo cb-hmscg-tm-nm")[1].get_text()
        team1_score = soup.find_all(class_ = "cb-ovr-flo")[8].get_text()
        team2_score = soup.find_all(class_ = "cb-ovr-flo")[10].get_text()

        a = print(f"{team1} : {team1_score}")
        b = print(f"{team2} : {team2_score}")

        notification.notify(
            title = "IPL SCORE :- ",
            message = f"{team1} : {team1_score}\n {team2} : {team2_score}",
            timeout = 15
        )

    elif "change my pass" in query:
        print("Ok Sir: \n")   
        new_pw = input("Enter new Password:- ")
        new_pass = open("password.txt","w")
        new_pass.write(new_pw)
        new_pass.close()
        print("Done Sir!")
        print(f"Your new password is {new_pw}")

    elif "edit schedule" in query:
     tasks = [] #Empty list 
     prit = (input("Do you want to clear old tasks (Plz type YES or NO)"))
     query = prit.lower()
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
    elif query!="yes" or "no":
        pass


    elif "show my schedule" in query: 
     file = open("tasks.txt")

    elif "lets play game" in query:
        print(str("Sure!"))
        time.sleep(0.2)
        print("I have many games available to play!")
        time.sleep(0.2)
        print("Press 1 to play Rock,Paper and Scissors")
        pri = (input(":- "))
        if pri == "1":
            rock()
        elif pri == "no":
            pass

    elif "telegram message" in query:
        telemsg()
     
    elif query.lower().startswith(("who is", "what is", "what are", "who are", "who were", "how")):
        query = query.replace("who is", "").replace("what is", "").replace("what are", "").replace("who are", "").replace("who were", "").strip()

        if query:
            result = get_wikipedia_summary(query)
            print(result)
        else:
            print("I'm sorry, I didn't catch the topic. Please try again.")

 #--@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@--#

 #--@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@--#


    else:
        sorry = input(f"I'm sorry, I don't have information about '{query}'. Do you want it to search on google? (yes/no): ")
        if sorry == "yes":
         print("Searching Google......")
         google_search_url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"
         webbrowser.open(google_search_url)
         print("This is what I could get regarding your query as it is not developed yet in my database of commands.")
        else:
            pass

# ----------------------------------------------------------------------------------------------------------------

def main():
    #password
    for i in range(3):
         a = input("Enter password to start operating Maruti...:- ")
         pw_file = open("password.txt","r")
         pw = pw_file.read()
         pw_file.close()
         if (a==pw):
          break
         elif (i==2 and a!=pw):
             exit()
            
         elif (a!=pw):
             print("try again...(only 3 chances!)")
    #for starting the project
    while True:
        
        

        user_query = input("Ask me a question (type 'exit' to end)(type 'list commands' to see commands): ")
        if user_query.lower() == 'exit':
            print("Goodbye!")
            break
        process_query(user_query)

if __name__ == "__main__":
    main()
