#################### All the Modules Imported ####################


import sys  # Import system library for exiting the program
import time  # Import time library for time-related functions
import pyautogui  # Import the library for GUI automation
import datetime  # Import datetime for handling date and time
from greeting import greetMe  # Import the greetMe function from the greeting module
from remember import recall_message, save_message  # Import functions for remembering and recalling messages
from Whatsapp import send_whatsapp_message, whatsapp_call  # Import WhatsApp functionalities
import requests   # Import the requests library for making HTTP requests
import webbrowser   # Import the webbrowser library for opening URLs in the default browser
import pywhatkit    # Import the pywhatkit library for automating tasks on the web
import wikipedia    # Import the wikipedia library for searching Wikipedia
from speaking  import speak, take_command, tcommand  # Import the speak function from the speaking module file
from ImageGen import generate_image
from WEATHERI import get_weather
from Telegrammsg import telemsg
from Direction import get_directions_to  # Move this to the top of the file with other imports
from Alarme  import Alarm  # Import the alarme function from the Alarme module file
from newsapi import NewsApiClient
from googletrans import Translator
import imdb
import wolframalpha

#################### Main Code ####################

    
# Function to execute commands based on user input
def assistant():
    while True:
        command = tcommand().lower()  # Take the user's voice input and convert it to lowercase
        
        if "arise" in command:  # Wake word detected
         greetMe()  # Call greetMe function upon successful authentication
         while True:  # Continuous loop for assistant functionality
                command = take_command()  # Take the user's command
                command.replace('ever','AvA')
                if 'hello' and 'how' in command:
                    print('')
                elif "hello" in command:
                    print("Hello, sir!")  # Greet the user
                    speak("Hello sir, how are you?")  # Greet the user
                elif "i am fine" in command:
                    print("Good to hear that, sir!")  # Respond to user's fine status
                    speak("That's great, sir.")  # Acknowledge user's response
                elif "how are you" in command:
                    print('Perfect sir')
                    speak("Perfect, sir.")  # Respond to the user's inquiry
                elif "thank you" in command:
                    print("You're welcome, sir!")  # Respond to user's gratitude
                    speak("You are welcome, sir.")  # Respond to thanks

                # Command to open applications
                elif "open" in command:
                    command = command.replace(" ", "").replace("ava", "").replace('open','')  # Clean up the command
                    print(f"Opening {command}.")  # Print what is being opened
                    speak(f"Opening {command}.")  # Speak the command
                    pyautogui.press('super')  # Press the Super (Windows) key
                    time.sleep(1)  # Wait for a moment
                    pyautogui.write(command)  # Type the command
                    time.sleep(0.5)  # Wait for a moment
                    pyautogui.press('enter')  # Press Enter to execute
                    time.sleep(1)  # Wait for application to open
                    speak(f'{command} opened.')  # Confirm opening of application

                # Command to identify the assistant
                elif "what is your name" in command or "who are you" in command:
                    print("I am Ava Hyperion, a personal AI assistant made by Gauransh Agrawal. My name AVA's full form is Assisstant in Vocal Adventure. My creation, was started on 17 October 2024 and today, I am his 2nd most liked creation. JARVIS, Just a rather very intelligent system, was his 1st ever creation in this field, so, it is most close to his heart but right now Sadly, it has glitched and is not in running. Thankyou Please tell what can I do for you.")
                    speak("I am Ava Hyperion, a personal AI assistant made by Gauransh Agrawal. My name AVA's full form is Assisstant in Vocal Adventure. My creation, was started on 17 October 2024 and today, I am his 2nd most liked creation. JARVIS, Just a rather very intelligent system, was his 1st ever creation in this field, so, it is most close to his heart but right now Sadly, it has glitched and is not in running. Thankyou Please tell what can I do for you. ")  # Introduce the assistant

                # Command to take printout
                elif "take printout" in command:
                    speak("How many copies do you want?")  # Ask for number of copies
                    copy = take_command().lower()  # Get user input
                    try:
                        copy = int(copy)  # Convert input to integer
                        speak("Taking printout in 5 seconds.")  # Inform user of printout
                        for i in range(5, 0, -1):  # Countdown before taking printout
                            speak(str(i))  # Speak the countdown
                            time.sleep(1)  # Wait for 1 second
                        pyautogui.hotkey("ctrl", "p")  # Press Ctrl + P to open print dialog
                        time.sleep(2.5)  # Wait for the print dialog to open
                        for _ in range(7):  # Navigate to the number of copies field
                            pyautogui.press("tab")  # Press Tab to move focus
                            time.sleep(0.5)  # Wait for a moment
                        pyautogui.write(str(copy))  # Type the number of copies
                        pyautogui.press("enter")  # Press Enter to confirm print
                        print("Printout command given!")  # Confirm command in console
                        speak("Printout command given!")  # Speak confirmation
                    except ValueError:  # Handle invalid input
                        speak("Please specify a valid number of copies.")  # Inform the user

                # Command to type a message
                elif 'type' in command:
                    command = command.replace('type', '').replace("ava", "")  # Clean up the command
                    pyautogui.write(command)  # Type the provided command
                    speak('written sir')

                # Command to tell the time
                elif "time" in command:
                    strTime = datetime.datetime.now().strftime("%H:%M")  # Get the current time
                    speak(f"Sir, the time is {strTime}.")  # Speak the current time

                # Command to remember a message
                elif "remember that" in command:
                    speak("What do you want me to remember?")  # Ask for the message
                    message_to_remember = take_command()  # Get the message from the user
                    save_message(message_to_remember)  # Save the message

                # Command to recall a message
                elif "what do you remember" in command:
                    recall_message()  # Recall saved messages

                # Command to send a message (WhatsApp)
                elif "send message to whatsapp" in command:
                    try:
                     send_whatsapp_message()  # Call the function to send WhatsApp message
                    except:
                     speak("This feature is currently unavailable.")  # Notify that the feature is unavailable

                # Command to make a call (WhatsApp)
                elif "call" in command:
                    try:
                        if "video" in command:  # Check if video call is requested
                            whatsapp_call(call_type="video")  # Make a video call
                        else:
                            whatsapp_call(call_type="voice")  # Make a voice call
                    except:
                        speak("This feature is currently unavailable.")  # Notify that the feature is unavailable

                # Command to take a screenshot
                elif 'take screenshot' in command:
                    speak('Taking screenshot.')  # Notify user of the action
                    avi = pyautogui.screenshot()  # Take a screenshot
                    avi.show()  # Display the screenshot
                    speak('Do you want me to save it for  you sir?')  # Ask if the user wants to save the screenshot
                    save_screenshot = take_command().lower()  # Get the user's response 
                    if 'yes' in save_screenshot:  # Check if the user wants to save the
                        speak('screenshot saved sir')  # Confirm that the screenshot has been saved
                        avi.save('Screenshots/screenshot.png')  # Save the screenshot as a file
                    else:
                        speak('screenshot not saved sir')

                # Command to click a photo
                elif "click my photo" in command:
                    speak("Okay sir, please wait a moment.")  # Inform user to wait
                    pyautogui.press("super")  # Open the application launcher
                    time.sleep(0.6)  # Wait for a moment
                    pyautogui.typewrite("camera")  # Type "camera" to search
                    pyautogui.press("enter")  # Press Enter to open the camera
                    speak("Waiting for the camera to be opened.")  # Notify user
                    time.sleep(4.5)  # Wait for the camera to open
                    speak("Smile Sir!")  # Prompt user to smile
                    time.sleep(0.5)  # Wait for a moment
                    pyautogui.press("enter")  # Take the photo
                    pyautogui.keyDown("alt")  # Prepare to close the camera
                    pyautogui.keyDown("fn")
                    pyautogui.press("f4")  # Close the camera
                    pyautogui.keyUp("fn")  # Release key
                    pyautogui.keyUp("alt")  # Release key

                # Command to send a birthday greeting
                elif "birthday" in command:
                    speak("What is the name of the birthday boy or girl?")  # Ask for name
                    name = take_command().lower()  # Get the name
                    # Birthday message creation
                    birthday_message = f"Happy Birthday {name}! Wishing you a super-duper, mega-awesome, extra-fantastic birthday to you. May your day be filled with silly jokes, funny faces, and endless laughter."
                    speak(birthday_message)

                # Command to open Spotify and play my playlist
                elif 'spotify' in command:
                    webbrowser.open('https://open.spotify.com/playlist/24Bq5xt6OSX95ok1HWNCQU')
                    time.sleep(4)
                    speak('Spotify is opened')
                    speak('playing your playlist')
                    time.sleep(2)
                    pyautogui.moveTo(45,430)
                    time.sleep(0.7)
                    pyautogui.leftClick()
                    time.sleep(0.7)
                    pyautogui.hotkey('alt','tab')
                    break

                #calculate
                elif 'calculate' in command:
                    command = command.replace("calculate", "").strip()
                    command = command.replace("plus", "+")
                    command = command.replace("minus", "-")
                    command = command.replace("multiply", "*")
                    command = command.replace("divide", "/")
                    command = command.replace("exponent", "**")
                    command = command.replace("Ava", "").strip()
                    try:
                        result = eval(command)  # Be careful with eval; ensure valid input
                        print(f"The result is {result}.")
                        speak(f"The result is {result}.")
                    except Exception as e:
                        print("Sorry, I could not compute that.")
                        speak("Sorry, I could not compute that.")

                elif "joke" in command:
                    response = requests.get("https://official-joke-api.appspot.com/random_joke")
                    joke = response.json()
                    print(f"{joke['setup']} ...")
                    speak(f"{joke['setup']} ...")
                    print(f"{joke['punchline']}")
                    speak(f"{joke['punchline']}")

                elif 'generate' and 'image' in command:
                    command = command.replace('Ava','')
                    command = command.replace('generate image','')        
                    command = command.replace('of','')
                    generate_image()

                elif 'search' and 'youtube' in command:
                    print("This is what I found for your search!")
                    speak("This is what I found for your search!") 
                    command = command.replace("search","")
                    command = command.replace("on youtube","")
                    command = command.replace("ava","")
                    web  = "https://www.youtube.com/results?search_query=" + command
                    webbrowser.open(web)
                    pywhatkit.playonyt(command)
                    speak("Done, Sir")

                elif 'search' and 'google' in command:
                    command = command.replace('Ava','')
                    command = command.replace('search','')
                    command = command.replace('about','')
                    command = command.replace('google','')
                    url = f"https://www.google.com/search?q={command}"
                    speak("Here are the search results.")
                    webbrowser.open(url)

                elif 'direct me to' in command:
                    destination = command.replace('direct me to', '').replace('ava', '').strip()
                    if destination:
                                get_directions_to(destination)
                    else:
                                speak("Please specify a destination.")
                elif "set alarm" in command:
                    speak("Please specify the time for the alarm in the format hours and minutes and seconds.")
                    alarm_time_str = take_command()
                    try:
                        # Split the input into hours, minutes, and seconds
                        hours, minutes, seconds = map(int, alarm_time_str.split(' and '))
                        
                        # Create a datetime object for today with the specified time
                        now = datetime.datetime.now()
                        alarm_time = now.replace(hour=hours, minute=minutes, second=seconds, microsecond=0)
                        
                        # If the time has already passed today, set it for tomorrow
                        if alarm_time <= now:
                            alarm_time += datetime.timedelta(days=1)
                        
                        Alarm.set_alarm(alarm_time)  # Set the alarm
                        speak(f"Alarm set for {alarm_time.strftime('%I:%M:%S %p')}.")
                    except ValueError:
                        speak("Invalid format! Please use the format: hours and minutes and seconds.")

                elif 'close' in command:
                    speak('Closing current window sir')
                    pyautogui.hotkey('fn','alt','f4')

                elif "weather" in command:
                    get_weather()

                elif "send message to telegram" in command:
                    try:
                        telemsg()
                    except:
                        speak('command not in operation right now')
                        
                elif 'translate' in command:
                    try:
                        translator = Translator()  # Initialize the translator object
                        sys.stdout.reconfigure(encoding='utf-8')
                        try:
                            speak("What would you like me to translate?")  # Ask for the phrase to translate
                            phrase_to_translate = take_command()  # Take the input phrase from the user
                            
                            speak("Which language should I translate it to?")  # Ask for the target language
                            target_language = take_command().lower()  # Take the target language from the user
                            
                            # Language codes for common languages
                            language_codes = {
                                'spanish': 'es',
                                'french': 'fr',
                                'german': 'de',
                                'hindi': 'hi',
                                'italian': 'it',
                                'japanese': 'ja',
                                'chinese': 'zh-cn',
                                'arabic': 'ar',
                                'portuguese': 'pt',
                                'russian': 'ru',
                                'korean': 'ko',
                                'bengali':'bn',
                                'punjabi':'pa',
                                'gujarati':'gu',
                                'marathi':'mr',
                                'tamil':'ta',
                                'telugu':'te',
                                'vietnamese':'vi',
                                'urdu':'ur',
                                'thai':'th',
                                'finish':'fi',
                                'serbian':'sr',
                            }
                            
                            # Check if the target language is supported
                            if target_language in language_codes:
                                translated_text = translator.translate(phrase_to_translate, dest=language_codes[target_language])
                                print(f"Translation in {target_language}: {translated_text.text}")  # Print the translation
                            else:
                                speak("Sorry, I don't support that language yet. Please try another language.")
                        
                        except Exception as e:
                            print("An error occurred while translating:", e)  # Print any errors to console
                            speak("Sorry, I couldn't translate the text due to an error.")
                    except:
                        speak('command not in operation right now')

                elif 'movie' in command:
                    try:
                        movies_db = imdb.IMDb()  # Initialize the IMDb database
                        speak("What movie would you like to search for?")  # Ask for the movie title
                        user_movie_title = take_command()  # Take the movie title from the user
                        
                        if user_movie_title:  # Check if user provided a title
                            speak(f'Searching for {user_movie_title}...')  # Provide feedback to the user
                            movies = movies_db.search_movie(user_movie_title)  # Search for the movie
                            
                            if movies:  # Check if any movies were found
                                first_movie = movies[0]  # Get the first movie from the results
                                title = first_movie.get('title', 'N/A')  # Get movie title or default to 'N/A'
                                year = first_movie.get('year', 'N/A')  # Get movie year or default to 'N/A'
                                
                                # Fetch detailed movie information for the first movie
                                movie_info = movies_db.get_movie(first_movie.movieID)  # Use movieID for detailed info
                                rating = movie_info.get('rating', 'N/A')  # Get rating or default to 'N/A'
                                plot = movie_info.get('plot outline', 'Plot summary not available.')  # Get plot
                                
                                # Provide detailed information to the user
                                print(f'{title} was released in {year} and has an IMDb rating of {rating}.')
                                speak(f'{title} was released in {year} and has an IMDb rating of {rating}.')
                                print(f'The plot summary is:\n {plot}.')
                                speak(f'The plot summary is: {plot}.')
                            else:
                                speak("Sorry, I couldn't find any movies matching that title.")  # Inform user if no movies found
                        else:
                            speak("I didn't catch that. Please try again.")  # Handle case where no input was given
                    except:
                        speak('command not in operation right now')

                # Command to answer questions like "what is," "who is," or "which is"
                elif "what is" in command or "who is" in command or "which is" in command:
                    app_id = 'YOUR_WOLFRAMALPHA_APP_ID_HERE'
                    client = wolframalpha.Client(app_id)
                    try:
                        # Determine the type of question and extract the relevant text
                        if "what is" in command.lower():
                            ind = command.lower().index('what is')
                            text = command[ind + 8:]  # Get the text after "what is"
                        elif "who is" in command.lower():
                            ind = command.lower().index('who is')
                            text = command[ind + 7:]  # Get the text after "who is"
                        elif "which is" in command.lower():
                            ind = command.lower().index('which is')
                            text = command[ind + 8:]  # Get the text after "which is"

                        # Query Wolfram Alpha for the answer
                        res = client.query(text)
                        ans = next(res.results).text  # Get the result text
                        print('The answer is ' + ans)
                        speak('The answer is ' + ans)
                    except StopIteration:
                        speak('I could not find that. Please try again.')
                    except Exception as e:
                        speak('An error occurred while fetching the answer.')
                        print(str(e))  # Print the error for debugging

                

                # Commands for video playback controls
                elif "pause" in command:
                    try:
                        pyautogui.hotkey('playpause')  # Pause video playback
                        speak("Video paused.")  # Confirm action
                    except:
                        speak('command not in operation right now')
                elif "play" in command:
                    try:
                        pyautogui.hotkey('playpause')  # Resume video playback
                        speak("Video played.")  # Confirm action
                    except:
                        speak('command not in operation right now')
                elif "mute" in command:
                    try:
                        pyautogui.hotkey("volumemute")  # Mute audio
                        speak("Video muted.")  # Confirm action
                    except:
                        speak('command not in operation right now')
                elif "volume up" in command:
                    try:
                        pyautogui.hotkey('volumeup')  # Increase volume
                        speak("Turning volume up, sir.")  # Confirm action
                    except:
                        speak('command not in operation right now')
                elif "volume down" in command:
                    try:
                        pyautogui.hotkey('volumedown')  # Decrease volume
                        speak("Turning volume down, sir.")  # Confirm action
                    except:
                        speak('command not in operation right now')

                elif 'latest news' in command:
                    try:
                        api_key = 'YOUR_NEWS_API_KEY_HERE'  # Use a valid News API key
                        newsapi = NewsApiClient(api_key=api_key)
                        top_headlines = newsapi.get_top_headlines(language='en', country='in')
                        articles = top_headlines['articles']
                        for article in articles[:5]:
                            print(article['title'])
                            speak(article['title'])
                    except:
                        print('There was an error... please try something else')
                        speak('There was an error please try something else')

                # Commands to quit or exit the assistant
                elif "quit" in command or "exit" in command or "bye" in command or "sleep" in command:
                    try:
                        print("Goodbye! Have a nice day, sir.")  # Print goodbye message
                        speak("Goodbye Have a nice day sir.")  # Speak goodbye message
                    except:    
                        exit()  # Exit the program

                elif 'search' and 'wikipedia'  in command:
                    try:
                        print("Searching from wikipedia....")
                        speak("Searching from wikipedia....")
                        command = command.replace("about","")
                        command = command.replace("search wikipedia","")
                        command = command.replace("ava","")
                        results = wikipedia.summary(command,sentences = 3)
                        print("According to wikipedia..\n")
                        speak("According to wikipedia..")
                        print(results)
                        speak(results)
                    except Exception as e:
                        speak("There was an error, couldn't fetch data ")
                        print(str(e)+'\n\n\n') 

               
                else:
                    print("Sorry, I didn't understand that. Please try again.\n\n")  # Handle unrecognized commands
                    speak("Sorry, I didn't understand that. Please try again.")  # Speak unrecognized command
#Starting The Code
if __name__ == "__main__":
    assistant()
