import time
import pyautogui

def sendMessage():
    print("1. Mom\n"
          "2. Papa\n"
          "3. Nani\n"
          "4. Chachi\n")

    name = input("Who do you wan to message:- ")
    if name == "mom":
        name = "8708859925"
    if name == "papa":
        name = "9991889000"
    msg = input("What msg to send:- ")
    pyautogui.press("super")
    pyautogui.write("Whatsapp")
    pyautogui.press("enter")
    time.sleep(2)
    pyautogui.write(name)
    time.sleep(0.9)
    pyautogui.moveTo(200,190)
    pyautogui.leftClick()
    time.sleep(0.9)
    pyautogui.moveTo(800,1010)
    pyautogui.leftClick()
    time.sleep(0.9)
    pyautogui.write(msg)
    pyautogui.press("enter")
    pyautogui.hotkey("alt","f4")
    print("Msg Sent, SIr\n")

def Call():
    number = input("Who do you wan to call:- ")

    if number == "mom":
        pyautogui.press("super")
        time.sleep(0.9)
        pyautogui.write("whatsapp")
        pyautogui.press("enter")
        time.sleep(3)
        pyautogui.moveTo(200,120)
        pyautogui.leftClick()
        time.sleep(0.5)
        pyautogui.write("8708859925")
        time.sleep(2)
        pyautogui.moveTo(200,180)
        pyautogui.leftClick()
        time.sleep(0.9)
        print("call started")
        pyautogui.moveTo(1830,70)
        pyautogui.leftClick()

    if number == "papa":
        pyautogui.press("super")
        time.sleep(0.9)
        pyautogui.write("whatsapp")
        pyautogui.press("enter")
        time.sleep(3)
        pyautogui.moveTo(200,120)
        pyautogui.leftClick()
        time.sleep(0.5)
        pyautogui.write("9991889000")
        time.sleep(2)
        pyautogui.moveTo(200,180)
        pyautogui.leftClick()
        time.sleep(0.9)
        print("call started")
        pyautogui.moveTo(1830,70)
        pyautogui.leftClick()


    if number == "Chachi":
        pyautogui.press("super")
        time.sleep(0.9)
        pyautogui.write("whatsapp")
        pyautogui.press("enter")
        time.sleep(3)
        pyautogui.leftClick()
        pyautogui.write("9812247495")
        time.sleep(2)
        pyautogui.moveTo(200,180)
        pyautogui.leftClick()
        time.sleep(0.9)
        print("call started")
        pyautogui.moveTo(1830,70)
        pyautogui.leftClick()

    if number == "Nani":
        pyautogui.press("super")
        time.sleep(0.9)
        pyautogui.write("whatsapp")
        pyautogui.press("enter")
        time.sleep(3)
        time.sleep(0.5)
        pyautogui.write("9728826273")
        time.sleep(2)
        pyautogui.moveTo(200,180)
        pyautogui.leftClick()
        time.sleep(0.9)
        print("call started")
        pyautogui.moveTo(1830,70)
        pyautogui.leftClick()
    else:
        pyautogui.press("super")
        time.sleep(0.9)
        pyautogui.write("whatsapp")
        pyautogui.press("enter")
        time.sleep(3)
        pyautogui.moveTo(200,120)
        pyautogui.leftClick()
        time.sleep(0.5)
        pyautogui.write(number)
        time.sleep(2)
        pyautogui.moveTo(200,180)
        pyautogui.leftClick()
        time.sleep(0.9)
        print("call started")
        pyautogui.moveTo(1830,70)
        pyautogui.leftClick()
