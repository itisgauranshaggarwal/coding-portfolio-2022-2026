import pyttsx3
import speech_recognition as sr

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

# Save the remembered message to a text file
def save_message(message):
    with open("remember.txt", "w") as file:
        file.write(message)
    print("Message saved:", message)
    speak("I will remember that.")

# Retrieve the remembered message from the text file
def recall_message():
    try:
        with open("remember.txt", "r") as file:
            remembered_message = file.read()
        if remembered_message:
            print("Recalling message:", remembered_message)
            speak(f"I remember you said: {remembered_message}")
        else:
            speak("I don't remember anything.")
    except FileNotFoundError:
        speak("I don't remember anything.")
