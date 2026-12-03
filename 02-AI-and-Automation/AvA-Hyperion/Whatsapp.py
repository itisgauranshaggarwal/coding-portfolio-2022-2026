import pyautogui
import time
import pyttsx3
import datetime
import speech_recognition as sr
from datetime import timedelta
from datetime import datetime

strTime = int(datetime.now().strftime("%H"))
update = int((datetime.now()+timedelta(minutes = 2)).strftime("%M"))

# Initialize the speech engine for text-to-speech
engine = pyttsx3.init()

# Function to convert text to speech
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Function to take voice input from the user
def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1  # Pause threshold before recognizing command
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-US')  # Using Google speech recognition
        print(f"User said: {query}\n")
    except Exception as e:
        print("Sorry, I didn't catch that. Please say that again.")
        return "None"  # In case of no recognition
    return query.lower()

# Function to send a WhatsApp message using the desktop app
def send_whatsapp_message():
    speak("Who do you want to send the message to?")
    contact_name = take_command().lower()

    if contact_name != "none":
        speak(f"What message do you want to send to {contact_name}?")
        message = take_command()

        # Open WhatsApp Desktop App (adjust the path if needed)
        speak("Opening WhatsApp.")
        pyautogui.hotkey('win', 's')
        time.sleep(1)
        pyautogui.write('WhatsApp')  # Searches for WhatsApp in the Start menu
        time.sleep(1)
        pyautogui.press('enter')  # Opens WhatsApp
        time.sleep(5)  # Wait for the app to open

        # Search for the contact
        pyautogui.hotkey('ctrl', 'f')
        time.sleep(1)
        pyautogui.write(contact_name)  # Type the contact name
        time.sleep(2)  # Wait to ensure the search completes
        pyautogui.moveTo(170, 190)  # Open the chat
        time.sleep(0.5)
        pyautogui.click()  # Click on the chat

        # Type and send the message
        time.sleep(2)
        pyautogui.write(message)
        pyautogui.press('enter')

        speak("Message sent successfully!")
    else:
        speak("I didn't get the contact name. Please try again.")

# Function to call someone through WhatsApp
def whatsapp_call(call_type="voice"):
    speak("Who do you want to call?")
    contact_name = take_command().lower()

    if contact_name != "none":
        speak(f"Opening WhatsApp to call {contact_name}.")

        # Open WhatsApp Desktop App (adjust the path if needed)
        pyautogui.hotkey('win', 's')
        time.sleep(2)
        pyautogui.write('WhatsApp')  # Searches for WhatsApp in the Start menu
        time.sleep(3)
        pyautogui.press('enter')  # Opens WhatsApp
        time.sleep(6)  # Wait for the app to open

        # Search for the contact
        pyautogui.hotkey('ctrl', 'f')
        time.sleep(3)
        pyautogui.write(contact_name)  # Type the contact name
        time.sleep(2)
        pyautogui.moveTo(250,180)
        pyautogui.leftClick()

        # Wait for the contact's chat to open
        time.sleep(5)

        if call_type == "voice":
            # Voice Call (Click the Voice Call button)
            speak(f"Initiating voice call to {contact_name}.")
            pyautogui.moveTo(1840,70)
            pyautogui.leftClick()
        elif call_type == "video":
            # Video Call (Click the Video Call button)
            speak(f"Initiating video call to {contact_name}.")
            pyautogui.moveTo(1790,70)
            pyautogui.leftClick()

        speak(f"{call_type.capitalize()} call initiated to {contact_name}.")
    else:
        speak("I didn't get the contact name. Please try again.")