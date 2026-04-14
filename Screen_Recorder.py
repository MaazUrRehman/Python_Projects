from tkinter import *
from tkinter import filedialog
import pyscreenrec

rec = pyscreenrec.ScreenRecorder()

ACTIVE_COLOR = "#20544a"
FADE_COLOR = "#9fbfb8"

timer_running = False
elapsed_seconds = 0

def fade(btn):
    btn.config(state=DISABLED, bg=FADE_COLOR)

def activate(btn):
    btn.config(state=NORMAL, bg=ACTIVE_COLOR)

# -------- TIMER LOGIC --------
def update_timer():
    global elapsed_seconds
    if timer_running:
        elapsed_seconds += 1
        hrs = elapsed_seconds // 3600
        mins = (elapsed_seconds % 3600) // 60
        secs = elapsed_seconds % 60
        timer_label.config(text=f"{hrs:02}:{mins:02}:{secs:02}")
        root.after(1000, update_timer)

# -------- BROWSE PATH --------
def browse_path():
    folder = filedialog.askdirectory()
    if folder:
        Pathname.set(folder)

# -------- RECORDING CONTROLS --------
def start_recording():
    global timer_running, elapsed_seconds

    file = Filename.get()
    path = Pathname.get()

    if file and path:
        full_path = f"{path}/{file}.mp4"
        rec.start_recording(full_path, 5)

        elapsed_seconds = 0
        timer_label.config(text="00:00:00")
        timer_label.place(y=230, x=230)

        timer_running = True
        update_timer()

        fade(startbutton)
        activate(pausebutton)
        fade(resumebutton)
        activate(savebutton)

def pause_recording():
    global timer_running
    rec.pause_recording()
    timer_running = False

    fade(pausebutton)
    activate(resumebutton)

def resume_recording():
    global timer_running
    rec.resume_recording()
    timer_running = True
    update_timer()

    fade(resumebutton)
    activate(pausebutton)

def stop_recording():
    global timer_running, elapsed_seconds
    rec.stop_recording()

    Filename.set("")
    Pathname.set("")

    timer_running = False
    elapsed_seconds = 0

    timer_label.config(
        text="Recording saved successfully",
        fg="green",
        font=("Arial", 12, "bold")
    )
    timer_label.place(y=230, x=180)

    activate(startbutton)
    fade(pausebutton)
    fade(resumebutton)
    fade(savebutton)

# -------- UI --------
root = Tk()
root.geometry("600x300")
root.title("Screen Recorder")
root.config(bg="#accbc5")
root.resizable(0, 0)

Label(root, text="Screen Recorder", font=("Arial", 20, "bold"),
      bg="#accbc5").place(y=20, x=160, width=300)

Label(root, text="File Name:", font=("Arial", 10, "bold"),
      bg="#accbc5").place(y=70, x=30)

Filename = StringVar()
Entry(root, textvariable=Filename).place(y=70, x=140, width=420)

Label(root, text="Save Path:", font=("Arial", 10, "bold"),
      bg="#accbc5").place(y=110, x=30)

Pathname = StringVar()
Entry(root, textvariable=Pathname).place(y=110, x=140, width=330)

Button(root, text="Browse", bg=ACTIVE_COLOR, fg="white", command=browse_path).place(y=108, x=480, width=80)

startbutton = Button(root, text="Start", bg=ACTIVE_COLOR, fg="white",
                     command=start_recording)
startbutton.place(y=160, x=80, width=100)

pausebutton = Button(root, text="Pause", bg=FADE_COLOR, fg="white",
                     state=DISABLED, command=pause_recording)
pausebutton.place(y=160, x=190, width=100)

resumebutton = Button(root, text="Resume", bg=FADE_COLOR, fg="white",
                      state=DISABLED, command=resume_recording)
resumebutton.place(y=160, x=300, width=100)

savebutton = Button(root, text="Stop & Save", bg=FADE_COLOR, fg="white",
                    state=DISABLED, command=stop_recording)
savebutton.place(y=160, x=410, width=100)

timer_label = Label(root, text="00:00:00", font=("Arial", 16, "bold"),
                    bg="#accbc5", fg="black")



root.mainloop()
