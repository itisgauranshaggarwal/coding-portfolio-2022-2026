import pyttsx3
import speech_recognition as sr
import requests
import openai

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

a = 'YOUR_OPENAI_API_KEY_HERE'

# Function to generate an image using DALL·E API
def generate_mage(prompt, api_key):
    try:
        # Set your OpenAI API key
        openai.api_key = api_key
        
        # Generate the image
        response = openai.images.create_variation(
            prompt=prompt,  # The image prompt
            n=1,  # Number of images to generate
            size="1024x1024"  # Image resolution
        )
        
        # Extract the image URL from the response
        image_url = response['data'][0]['url']
        
        # Return the image URL
        return image_url
    
    except Exception as e:
        # Handle any errors that occur
        print(f"Failed to generate image: {e}")
        speak(f"Failed to generate image: {e}")
        return None

# Example usage of the function
def generate_image():
    # Replace with your actual API key
    api_key = a
    
    # Replace with your desired prompt
    speak('sir please describe your idea ')
    prompt = take_command()
    
    # Call the function to generate the image
    image_url = generate_mage(prompt, api_key)
    
    if image_url:
        print(f"Image generated successfully: {image_url}")
    else:
        print("Image generation failed.")
