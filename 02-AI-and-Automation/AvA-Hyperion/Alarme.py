import pyttsx3
import speech_recognition as sr
import datetime
import time

# Initialize the speech engine for text-to-speech
engine = pyttsx3.init()

# Function to convert text to speech
def speak(text):
    engine.say(text)  # Pass the text to the speech engine
    engine.runAndWait()  # Wait until the speech is finished

# Function to take voice input from the user
def take_command():
    r = sr.Recognizer()  # Create a Recognizer instance
    with sr.Microphone() as source:  # Use the microphone as the source
        print("Listening...")  # Notify user that listening has started
        r.pause_threshold = 1  # Set a pause threshold before recognizing the command
        audio = r.listen(source)  # Listen for audio input

    try:
        print("Recognizing...")  # Notify that recognition is in progress
        query = r.recognize_google(audio, language='en-US')  # Use Google speech recognition
        print(f"User said: {query}\n")  # Print the recognized text
    except Exception as e:  # Catch any exceptions
        print(f"Error: {str(e)}")  # Print the error message
        print("Sorry, I didn't catch that. Please say that again.")  # Prompt user to try again
        return "none"  # Return "none" if recognition fails
    return query.lower()  # Return the recognized command in lowercase


# Alarm class to manage alarms
class Alarm:
    def __init__(self):
        self.alarms = []  # List to store alarm times
        self.running = True  # Control the running state

    def set_alarm(self, alarm_time):
        """Set an alarm at a specific time."""
        self.alarms.append(alarm_time)
        print(f"Alarm set for {alarm_time.strftime('%H and %M and %S')}")  # Notify user
        speak(f"Alarm set for {alarm_time.strftime('%H and %M and %S')}")  # Notify user

    def check_alarms(self):
        """Check and trigger alarms."""
        while self.running:
            now = datetime.datetime.now()
            for alarm in self.alarms:
                if now >= alarm:
                    print(f"Alarm ringing for {alarm.strftime('%H and %M and %S')}!")
                    speak(f"Alarm ringing for {alarm.strftime('%H:%M:%S')}!")
                    self.alarms.remove(alarm)  # Remove the alarm once it rings
            time.sleep(30)  # Check every 30 seconds

    def stop(self):
        """Stop the alarm checking thread."""
        self.running = False