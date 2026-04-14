import tkinter as tk
from tkinter import filedialog, messagebox, colorchooser

def new_file():
    text.delete(1.0, tk.END)

def open_file():
    file_path = filedialog.askopenfilename(defaultextension=".txt",
                                           filetypes=[("Text Documents", "*.txt"),
                                                      ("All Files", "*.*")])
    if file_path:
        text.delete(1.0, tk.END)
        with open(file_path, "r") as file:
            text.insert(tk.END, file.read())
            
def save_file():
    file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                             filetypes=[("Text Documents", "*.txt"),
                                                        ("All Files", "*.*")])
    if file_path:
        with open(file_path, "w") as file:
            file.write(text.get(1.0, tk.END))
            messagebox.showinfo("Save File", "File saved successfully!")

def font_bold():
    try:
        # Check if text is selected
        if text.tag_ranges("sel"):
            current_tags = text.tag_names("sel.first")
            if "bold" in current_tags:
                text.tag_remove("bold", "sel.first", "sel.last")
            else:
                text.tag_add("bold", "sel.first", "sel.last")
                text.tag_configure("bold", font=("Arial", 14, "bold"))
        else:
            # If no text is selected, show a message
            messagebox.showinfo("No Selection", "Please select some text first")
    except tk.TclError:
        # Handle the case when no text is selected
        messagebox.showinfo("No Selection", "Please select some text first")

def font_italic():
    try:
        # Check if text is selected
        if text.tag_ranges("sel"):
            current_tags = text.tag_names("sel.first")
            if "italic" in current_tags:
                text.tag_remove("italic", "sel.first", "sel.last")
            else:
                text.tag_add("italic", "sel.first", "sel.last")
                text.tag_configure("italic", font=("Arial", 14, "italic"))
        else:
            # If no text is selected, show a message
            messagebox.showinfo("No Selection", "Please select some text first")
    except tk.TclError:
        # Handle the case when no text is selected
        messagebox.showinfo("No Selection", "Please select some text first")

def font_underline():
    try:
        # Check if text is selected
        if text.tag_ranges("sel"):
            current_tags = text.tag_names("sel.first")
            if "underline" in current_tags:
                text.tag_remove("underline", "sel.first", "sel.last")
            else:
                text.tag_add("underline", "sel.first", "sel.last")
                text.tag_configure("underline", font=("Arial", 14, "underline"))
        else:
            # If no text is selected, show a message
            messagebox.showinfo("No Selection", "Please select some text first")
    except tk.TclError:
        # Handle the case when no text is selected
        messagebox.showinfo("No Selection", "Please select some text first")

def font_color():
    try:
        # Check if text is selected
        if text.tag_ranges("sel"):
            color = colorchooser.askcolor(title="Select Font Color")
            if color:
                text.tag_add("color", "sel.first", "sel.last")
                text.tag_configure("color", foreground=color[1])
        else:
            # If no text is selected, show a message
            messagebox.showinfo("No Selection", "Please select some text first")
    except tk.TclError:
        # Handle the case when no text is selected
        messagebox.showinfo("No Selection", "Please select some text first")

def exit_editor():
    root.quit()

root = tk.Tk()
root.title("Simple Text Editor")
root.geometry("800x600")

menu = tk.Menu(root)
root.config(menu=menu)
file_menu = tk.Menu(menu)
menu.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=exit_editor)

Edit_menu = tk.Menu(menu)
menu.add_cascade(label="Edit", menu=Edit_menu)
Edit_menu.add_command(label="Bold", command=font_bold)
Edit_menu.add_command(label="Italic", command=font_italic)
Edit_menu.add_command(label="Underline", command=font_underline)
Edit_menu.add_command(label="Font Color", command=font_color)

text = tk.Text(root, wrap=tk.WORD, font=("Arial", 14))
text.pack(fill="both", expand=True)

root.mainloop()