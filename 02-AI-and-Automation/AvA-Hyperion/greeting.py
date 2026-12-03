import pyttsx3
import datetime

# Initialize the speech engine for text-to-speech
engine = pyttsx3.init()

# Function to convert text to speech
def speak(text):
    engine.say(text)
    engine.runAndWait()

def greetMe():
    hour = int(datetime.datetime.now().hour)
    current_time = datetime.datetime.now().strftime("%I:%M %p")  # Get the current time in 12-hour format

    if hour >= 0 and hour <= 12:
        print("initializing systems...")
        speak("initializing systems...")
        print("Good Morning, sir")
        speak("Good Morning, sir")
    elif hour > 12 and hour <= 18:
        print("initializing systems...")
        speak("initializing systems...")
        print("Good Afternoon, sir")
        speak("Good Afternoon, sir")
    else:
        print("initializing systems...")
        speak("initializing systems...")
        print("Good Evening, sir")
        speak("Good Evening, sir")

    print(f"The current time is {current_time}.")
    speak(f"The current time is {current_time}.")
    
    print("How can I help you today?")
    speak("How can I help you today?")