import customtkinter as ctk
import tkinter
from tkinter import *
#to install theese go to your terminal and type: pip install customtkinter
#and also: pip install tkinter


#this makes the app
app = ctk.CTk()

#this sets the size and title of the app
app.geometry("400x300")
app.title("Test App")

#this sets the theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

#this is what the button in the app does
def say_hello():
    print("Hey Eveyone!")

#this makes the button
btn = ctk.CTkButton(master=app,
 text="This Button Says Hello",
 command=say_hello,
  hover_color="#660202",
   corner_radius=32,
    fg_color="#FF0000")

    #this makes the button apear in the widndow
btn.pack(padx=10, pady=10, anchor='center')

#this loops the app so it stays open
app.mainloop()



