from speaking import speak, take_command
import pyautogui, time


# telemsg function for sending message via Telegram
def telemsg():
 try:
    speak('Whom to send the msg')
    person = take_command()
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
    pyautogui.write(person)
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
 except:
     speak("Sorry, unable to send message, sir.")

