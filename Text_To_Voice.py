import tkinter as tk
from tkinter import *
from tkinter import filedialog, messagebox
from tkinter.ttk import Combobox
import pyttsx3
import os
import threading


engine = pyttsx3.init()
savedfile = ""


def speakNow():
    text = text_area.get(1.0, END).strip()
    if not text:
        messagebox.showwarning("No Text", "Please enter some text to convert to speech!")
        return

    gender = gender_combo.get()
    speed = speed_combo.get()

    def run_tts():
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')

        if speed == "Slow":
            engine.setProperty('rate', 125)
        elif speed == "Normal":
            engine.setProperty('rate', 175)
        else:
            engine.setProperty('rate', 225)

        if gender == "Male":
            engine.setProperty('voice', voices[0].id)
        else:
            engine.setProperty('voice', voices[1].id)

        engine.say(text)
        engine.runAndWait()
        engine.stop()

    threading.Thread(target=run_tts, daemon=True).start()

def saveAudio():
    text = text_area.get(1.0, END).strip()
    filename = Filename.get().strip()

    if not text:
        messagebox.showwarning("No Text", "Please enter text to save!")
        return

    if not filename:
        messagebox.showwarning("No File Name", "Please enter file name!")
        return

    path = filedialog.askdirectory()
    if not path:
        return

    gender = gender_combo.get()
    speed = speed_combo.get()

    def run_save():
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')

        if speed == "Slow":
            engine.setProperty('rate', 125)
        elif speed == "Normal":
            engine.setProperty('rate', 175)
        else:
            engine.setProperty('rate', 225)

        if gender == "Male":
            engine.setProperty('voice', voices[0].id)
        else:
            engine.setProperty('voice', voices[1].id)

        file_path = os.path.join(path, filename + ".mp3")
        engine.save_to_file(text, file_path)
        engine.runAndWait()
        engine.stop()

        # 🔑 Update UI safely from main thread
        root.after(0, on_save_success)

    threading.Thread(target=run_save, daemon=True).start()

def on_save_success():
    save_label.config(text="Audio saved successfully")
    Filename.set("")              # clear file name
    text_area.delete(1.0, END)    # clear text area


root = Tk()
root.title("Text to Voice Converter")
root.geometry("900x450")
root.config(bg="#305065")
root.resizable(0, 0)

top_frame = Frame(root, bg="white", width=900, height=80)
top_frame.place(x=0, y=0)

title_label = Label(top_frame, text="Text to Voice Converter", font=("Arial", 24, "bold"), bg="white", fg="#305065")
title_label.place(x=250, y=30)

text_area = Text(root, yscrollcommand="vertical", font=("Arial", 14), relief=GROOVE, wrap=WORD, bg="#f0f0f0")
text_area.place(x=50, y=120, width=500, height=250)

gender_label=Label(root, text="Voice", font=("Arial", 14), bg="#305065", fg="white").place(x=630, y=120)
gender_combo = Combobox(root, values=["Male", "Female"], state="readonly", font=("Arial", 12), width=10)
gender_combo.place(x=600, y=160)
gender_combo.set("Male")

speed_label=Label(root, text="Speed", font=("Arial", 14), bg="#305065", fg="white").place(x=740, y=120)
speed_combo = Combobox(root, values=["Slow", "Normal", "Fast"], state="readonly", font=("Arial", 12), width=10)
speed_combo.place(x=720, y=160)
speed_combo.set("Normal")

speak_button = Button(root, text="Speak", font=("Arial", 14, "bold"), bg="white", fg="#305065", width=10, command=speakNow)
speak_button.place(x=650, y=210)

save_button = Button(root, text="Save", font=("Arial", 14, "bold"), bg="white", fg="#305065", width=10, command=saveAudio)
save_button.place(x=650, y=260)

Label(root, text="File Name:", font=("Arial", 10, "bold"),
      bg="#305065", fg="white").place(y=320, x=600)

Filename = StringVar()
entry = Entry(root, textvariable=Filename)
entry.place(y=340, x=600, width=200)

save_label = Label(root, text="", font=("Arial", 8),
                   bg="#305065", fg="white")
save_label.place(y=370, x=600)

root.mainloop()
