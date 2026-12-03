import requests
import pyttsx3
import webbrowser
import speech_recognition as sr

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


# Function to get directions and information from Google Maps API
def get_directions_to(destination):
    api_key = 'YOUR_GOOGLE_MAPS_API_KEY'
    print('Sir, please tell the starting destination')
    speak('sir please tell the starting destination')
    origin = take_command() 
    url = f"https://maps.googleapis.com/maps/api/directions/json?origin={origin}&destination={destination}&key={api_key}"

    response = requests.get(url)
    data = response.json()

    try:
        if len(data['routes']) > 0:
            route = data['routes'][0]['legs'][0]
            distance = route['distance']['text']
            duration = route['duration']['text']
            speak(f"The distance to {destination} is {distance} and it will take approximately {duration}.")
            webbrowser.open(f"https://www.google.com/maps/dir/{origin}/{destination}")
        else:
            speak("Sorry, I couldn't find directions to that location.")
    except Exception as e:
        speak("There was an error retrieving the directions.")
        print(f"Error: {e}")
