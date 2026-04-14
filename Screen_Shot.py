import pyautogui
import tkinter as tk
from tkinter import filedialog, messagebox
import os

def take_screenshot():
    add_data = entry.get()
    
    if not add_data:
        messagebox.showerror("Error", "Please select a folder first!")
        return
        
    if not os.path.exists(add_data):
        try:
            os.makedirs(add_data)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to create folder:\n{str(e)}")
            return
    
    base_filename = "screenshot.png"
    counter = 1
    filename = base_filename
    
    while os.path.exists(os.path.join(add_data, filename)):
        name, ext = os.path.splitext(base_filename)
        filename = f"{name}_{counter}{ext}"
        counter += 1
    
    path = os.path.join(add_data, filename)
    
    try:
        screenshot = pyautogui.screenshot()
        screenshot.save(path)
        messagebox.showinfo("Success", f"Screenshot saved successfully!\n{path}")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save screenshot:\n{str(e)}")

def select_folder():
    folder_selected = filedialog.askdirectory(title="Select Folder to Save Screenshot")
    
    if folder_selected: 
        entry.delete(0, tk.END) 
        entry.insert(0, folder_selected)  

def select_screen_area():
    top = tk.Toplevel(win)
    top.attributes('-fullscreen', True)
    top.attributes('-alpha', 0.3)  
    top.attributes('-topmost', True)
    top.configure(bg='black')
    
    start_x = start_y = end_x = end_y = 0
    rect = None
    
    def on_mouse_down(event):
        nonlocal start_x, start_y, rect
        start_x, start_y = event.x, event.y
        
        if rect:
            canvas.delete(rect)
        rect = canvas.create_rectangle(start_x, start_y, start_x, start_y, outline='red', width=2, fill='blue', stipple='gray50')
    
    def on_mouse_drag(event):
        nonlocal rect
        if rect:
            canvas.coords(rect, start_x, start_y, event.x, event.y)
    
    def on_mouse_up(event):
        nonlocal start_x, start_y
        end_x, end_y = event.x, event.y
        
        x1 = min(start_x, end_x)
        y1 = min(start_y, end_y)
        x2 = max(start_x, end_x)
        y2 = max(start_y, end_y)
        
        top.destroy() 
        
        if abs(x2 - x1) > 10 and abs(y2 - y1) > 10:  
            take_area_screenshot(x1, y1, x2, y2)
    
    def cancel_selection(event):
        if event.keysym == 'Escape':
            top.destroy()
    
    canvas = tk.Canvas(top, highlightthickness=0, bg='black')
    canvas.pack(fill=tk.BOTH, expand=True)
    
    canvas.bind("<ButtonPress-1>", on_mouse_down)
    canvas.bind("<B1-Motion>", on_mouse_drag)
    canvas.bind("<ButtonRelease-1>", on_mouse_up)
    top.bind("<Escape>", cancel_selection)
    
def take_area_screenshot(x1, y1, x2, y2):
    add_data = entry.get()
    
    if not add_data:
        messagebox.showerror("Error", "Please select a folder first!")
        return
    
    if not os.path.exists(add_data):
        try:
            os.makedirs(add_data)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to create folder:\n{str(e)}")
            return
    
    base_filename = "screenshot_area.png"
    counter = 1
    filename = base_filename
    
    while os.path.exists(os.path.join(add_data, filename)):
        name, ext = os.path.splitext(base_filename)
        filename = f"{name}_{counter}{ext}"
        counter += 1
    
    path = os.path.join(add_data, filename)
    
    try:
        screenshot = pyautogui.screenshot(region=(x1, y1, x2-x1, y2-y1))
        screenshot.save(path)
        messagebox.showinfo("Success", f"Area screenshot saved successfully!\n{path}")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save screenshot:\n{str(e)}")

win = tk.Tk()
win.title("Screen Shot App")
win.geometry("700x700")
win.configure(bg="#accbc5")
win.resizable(0,0)

label = tk.Label(win, text="Save Folder Path:", font=("Arial", 12, "bold"), bg="#accbc5")
label.place(y=20, x=170, height=30, width=250)

entry = tk.Entry(win, font=("Arial", 10, "bold"))
entry.place(y=60, x=170, height=50, width=300)

browse_btn = tk.Button(win, text="Browse", font=("Arial", 10, "bold"), bg="#4a6b65", fg="white", command=select_folder)
browse_btn.place(y=60, x=480, height=50, width=80)

full_btn = tk.Button(win, text="Take Full Screenshot", font=("Arial", 10, "bold"), bg="#3b5752", fg="white", command=take_screenshot)
full_btn.place(y=140, x=170, height=70, width=350)

area_btn = tk.Button(win, text="Select Area for Screenshot", font=("Arial", 10, "bold"), bg="#2b4742", fg="white", command=select_screen_area)
area_btn.place(y=240, x=170, height=70, width=350)

status_label = tk.Label(win, text="", font=("Arial", 9), bg="#accbc5", fg="#2b4742")
status_label.place(y=460, x=60, height=30, width=380)

win.mainloop()