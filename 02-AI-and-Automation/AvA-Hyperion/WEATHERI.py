import requests  # Import the requests library to make API calls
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


# Function to get the weather of Hisar
def get_weather():
    api_key = "YOUR_OPENWEATHERMAP_API_KEY_HERE"
    print('Name the city please')
    speak("Name the city please")
    city = take_command()
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city},IN&appid={api_key}&units=metric"  # API URL with city and API key
    
    try:
        response = requests.get(url)  # Make a GET request to fetch the weather data
        data = response.json()  # Parse the response as JSON
        
        if data["cod"] == 200:  # Check if the response is successful
            main = data["main"]
            weather_desc = data["weather"][0]["description"]
            temp = main["temp"]
            humidity = main["humidity"]
            wind_speed = data["wind"]["speed"]

            # Prepare the weather report
            weather_report = (f"The current weather in {city} is {weather_desc} with a temperature of {temp}°C. "
                              f"Humidity is {humidity}% and the wind speed is {wind_speed} meters per second.")
            print(weather_report)  # Print the weather report
            speak(weather_report)  # Speak the weather report
        else:
            speak(f"Sorry, I couldn't fetch the weather for {city}.")
    except Exception as e:
        speak(f"An error occurred: {str(e)}")
