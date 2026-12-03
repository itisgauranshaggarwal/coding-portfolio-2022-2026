from tkinter import *


window = Tk()

window.geometry("820x820")

window.title("Gauransh")

#icon = PhotoImage(file='logo.png') 
#window.iconphoto(True,icon)

window.config(background="orange") 

label = Label(window,text="Hi Everyone!",font=('Arial','20','bold'))
label.place(x=0,y=10)

label = Label(window,
              text="My name is Gauransh And I am learning Python right Now!",
              font=('Arial','20','underline'),
              fg="white",
              bg='red',
              relief=RAISED,
              bd=10,
              padx=10,
              pady=20)


label.place(x=0,y=45)




window.mainloop()