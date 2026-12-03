import pyttsx3, speech_recognition as sr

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

def tcommand():
    print("What is the password?")
    speak("What is the password")
    r = sr.Recognizer()  # Create a Recognizer instance
    with sr.Microphone() as source:  # Use the microphone as the source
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

