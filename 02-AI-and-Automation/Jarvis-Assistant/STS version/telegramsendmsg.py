import pyautogui
import time
import speech_recognition
import pyttsx3

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
rate = engine.setProperty("rate", 150)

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

def telemsg():
 speak("What message to send: ")
 qury = take_command().lower()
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
 speak("message sent, sir.")
