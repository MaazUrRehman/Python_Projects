from tkinter import *
from tkinter import ttk
from tkinter.ttk import Combobox
from googletrans import Translator, LANGUAGES

def change(text="type", src="English", dest="Urdu"):
    text1 = text
    src1 = src
    dest1 = dest
    trans = Translator()
    trans1 = trans.translate(text=text1, src=src1, dest=dest1)
    return trans1

def data():
    s = combo_source.get()
    d = combo_destination.get()
    msg = source_lang_entry.get(1.0, END)
    convertedText = change(text = msg, src=s, dest=d)
    text = convertedText.text
    destination_lang_entry.delete(1.0, END)
    destination_lang_entry.insert(END, text)


root = Tk()
root.title("Translator")
root.geometry("500x800")
root.configure(bg="#497B92")

label_txt = Label(root, text="Google Translator", font=("Helvetica", 24, "bold"), bg="#497B92", fg="white")
label_txt.pack(pady=20)

source_lang_label = Label(root, text="Source Language:", font=("Helvetica", 14), bg="#497B92", fg="white")
source_lang_label.pack(pady=10, padx=10, anchor='w')

source_lang_entry = Text(root, height=8, font=("Helvetica", 12), bg="#D9E4E8")
source_lang_entry.pack(pady=5, padx=10, fill=X)

list_text = list(LANGUAGES.values())

control_frame = Frame(root, bg="#497B92", padx=20, pady=20)
control_frame.pack(pady=5, padx=10, fill=X)


combo_source = Combobox(control_frame, values=list_text, width=12, font=("Helvetica", 12))
combo_source.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
combo_source.set("English")


translate_button = Button(control_frame, text="Translate", font=("Helvetica", 14, "bold"),fg="white", bg="#025D9A",relief=RAISED, command=data)
translate_button.grid(row=0, column=1, padx=20, pady=10)


combo_destination = Combobox(control_frame, values=list_text, width=12, font=("Helvetica", 12))
combo_destination.grid(row=0, column=2, padx=10, pady=10, sticky="ew")
combo_destination.set("Urdu")


control_frame.columnconfigure(0, weight=1)
control_frame.columnconfigure(1, weight=0)
control_frame.columnconfigure(2, weight=1)

destination_lang_label = Label(root, text="Destination Language:", font=("Helvetica", 14), bg="#497B92", fg="white")
destination_lang_label.pack(pady=10, padx=10, anchor='w')

destination_lang_entry = Text(root, height=8, font=("Helvetica", 12), bg="#D9E4E8")
destination_lang_entry.pack(pady=5, padx=10, fill=X)



root.mainloop()