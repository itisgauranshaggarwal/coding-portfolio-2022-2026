from tkinter import * #pip install tkinter
from PIL import Image,ImageTk,ImageSequence #pip install Pillow
import time
import pygame  #pip install pygame
from pygame import mixer
mixer.init()

root = Tk()
root.geometry("1000x900")

def play_gif():
    root.lift()
    root.attributes("-topmost",True)
    global img
    img = Image.open("img.gif")
    lbl = Label(root)
    lbl.place(x=0,y=0)
    i=0
    mixer.music.load#(enter the music file address)
    mixer.music.play()
    
    for img in ImageSequence.Iterator(img):
        img = img.resize((900,600))
        img = ImageTk.PhotoImage(img)
        lbl.config(image=img)
        root.update()
        time.sleep(0.05)
    root.destroy()
root.mainloop()