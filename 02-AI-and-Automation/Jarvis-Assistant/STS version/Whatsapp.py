import pywhatkit
import pyttsx3
import datetime
import speech_recognition
import time
from datetime import timedelta
from datetime import datetime
import pyautogui

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
rate = engine.setProperty("rate",170)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()
def takeCommand():
    r = speech_recognition.Recognizer()
    with speech_recognition.Microphone() as source:
        print("Listening.....")
        r.pause_threshold = 1
        r.energy_threshold = 300
        audio = r.listen(source,0,4)

    try:
        print("Understanding..")
        query  = r.recognize_google(audio,language='en-in')
        print(f"You Said: {query}\n")
    except Exception as e:
        print("Say that again")
        return "None"
    return query

strTime = int(datetime.now().strftime("%H"))
update = int((datetime.now()+timedelta(minutes = 2)).strftime("%M"))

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

def sendMessage():
    speak("Who do you wan to message")
    print("1. Mom\n"
          "2. Papa\n"
          "3. Nani\n"
          "4. Chachi\n")
    query = take_command().lower()
    if query == "mom":
        query = take_command().lower()
        pywhatkit.sendwhatmsg("+91_YOUR_CONTACT_1_NUMBER",message,time_hour=strTime,time_min=update)
    if query == "papa":
        
        pywhatkit.sendwhatmsg("+91_YOUR_CONTACT_2_NUMBER",message,time_hour=strTime,time_min=update)
    if query == "Chachi":
        query = take_command().lower()
        message = query
        pywhatkit.sendwhatmsg("+91_YOUR_CONTACT_3_NUMBER",message,time_hour=strTime,time_min=update)
    if query == "Nani":
        speak("Whats the message")
        query = take_command().lower()
        message = query
        pywhatkit.sendwhatmsg("+91_YOUR_CONTACT_4_NUMBER",message,time_hour=strTime,time_min=update)
    else:
        speak("I don't have there number ")
        pass


def Call():
    speak("Who do you wan to call")
    print("Who do you wan to call")
    number = take_command().lower()

    if number == "mom":
        pyautogui.press("super")
        time.sleep(0.9)
        pyautogui.write("whatsapp")
        pyautogui.press("enter")
        time.sleep(3)
        pyautogui.moveTo(200,120)
        pyautogui.leftClick()
        time.sleep(0.5)
        pyautogui.write("YOUR_CONTACT_1_NUMBER")
        time.sleep(2)
        pyautogui.moveTo(200,180)
        pyautogui.leftClick()
        time.sleep(0.9)
        speak("call started")
        pyautogui.moveTo(1830,70)
        pyautogui.leftClick()

    if number == "papa":
        pyautogui.press("super")
        time.sleep(0.9)
        pyautogui.write("whatsapp")
        pyautogui.press("enter")
        time.sleep(3)
        pyautogui.moveTo(200,120)
        pyautogui.leftClick()
        time.sleep(0.5)
        pyautogui.write("YOUR_CONTACT_2_NUMBER")
        time.sleep(2)
        pyautogui.moveTo(200,180)
        pyautogui.leftClick()
        time.sleep(0.9)
        speak("call started")
        pyautogui.moveTo(1830,70)
        pyautogui.leftClick()


    if number == "Chachi":
        pyautogui.press("super")
        time.sleep(0.9)
        pyautogui.write("whatsapp")
        pyautogui.press("enter")
        time.sleep(3)
        pyautogui.leftClick()
        pyautogui.write("YOUR_CONTACT_3_NUMBER")
        time.sleep(2)
        pyautogui.moveTo(200,180)
        pyautogui.leftClick()
        time.sleep(0.9)
        speak("call started")
        pyautogui.moveTo(1830,70)
        pyautogui.leftClick()

    if number == "Nani":
        pyautogui.press("super")
        time.sleep(0.9)
        pyautogui.write("whatsapp")
        pyautogui.press("enter")
        time.sleep(3)
        time.sleep(0.5)
        pyautogui.write("YOUR_CONTACT_4_NUMBER")
        time.sleep(2)
        pyautogui.moveTo(200,180)
        pyautogui.leftClick()
        time.sleep(0.9)
        speak("call started")
        pyautogui.moveTo(1830,70)
        pyautogui.leftClick()
    else:
        pyautogui.press("super")
        time.sleep(0.9)
        pyautogui.write("whatsapp")
        pyautogui.press("enter")
        time.sleep(3)
        pyautogui.moveTo(200,120)
        pyautogui.leftClick()
        time.sleep(0.5)
        pyautogui.write(number)
        time.sleep(2)
        pyautogui.moveTo(200,180)
        pyautogui.leftClick()
        time.sleep(0.9)
        speak("call started")
        pyautogui.moveTo(1830,70)
        pyautogui.leftClick()