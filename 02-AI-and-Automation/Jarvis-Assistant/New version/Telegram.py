import pyautogui
import time


# Function to send telegram mesg
def telemsg():
 qury = input("What message to send: ")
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
 pyautogui.write("Saved Messages")
 time.sleep(0.9)
 pyautogui.moveTo(300,100)
 pyautogui.leftClick()
 time.sleep(0.9)
 pyautogui.moveTo(1000,1010)
 pyautogui.leftClick()
 pyautogui.write(qury)
 pyautogui.press("enter")
 pyautogui.hotkey("alt","f4")
 print("message sent, sir.")