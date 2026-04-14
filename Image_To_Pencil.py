import cv2
import numpy as np
from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os

root = Tk()
root.title("AI Image Sketch & Illustration Tool")
root.geometry("1150x650")
root.configure(bg="#121212")

img_original = None
img_sketch = None
img_cartoon = None
DOWNLOAD_PATH = os.path.join(os.path.expanduser("~"), "Downloads")


# ---------- Image Processing ----------
def make_sketch(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    inv = 255 - gray
    blur = cv2.GaussianBlur(inv, (9, 9), 0)
    sketch = cv2.divide(gray, 255 - blur, scale=200)
    return sketch


def make_cartoon(image):
    # Smooth skin
    smooth = cv2.bilateralFilter(image, 12, 120, 120)

    # Increase colors
    hsv = cv2.cvtColor(smooth, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv)
    s = cv2.add(s, 50)   # color boost
    v = cv2.add(v, 20)   # brightness boost
    hsv = cv2.merge([h, s, v])
    color = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

    # Sharp edges
    gray = cv2.cvtColor(color, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 70, 150)
    edges = cv2.dilate(edges, None)

    edges = cv2.bitwise_not(edges)
    cartoon = cv2.bitwise_and(color, color, mask=edges)

    return cartoon



# ---------- UI Functions ----------
def upload_image():
    global img_original
    path = filedialog.askopenfilename(filetypes=[("Images","*.jpg *.png *.jpeg")])
    if path:
        img_original = cv2.imread(path)
        display_image(img_original, original_panel)

def generate_sketch():
    global img_sketch
    if img_original is None:
        messagebox.showerror("Error","Upload Image First!")
        return
    img_sketch = make_sketch(img_original)
    display_image(img_sketch, sketch_panel, gray=True)

def generate_cartoon():
    global img_cartoon
    if img_original is None:
        messagebox.showerror("Error","Upload Image First!")
        return
    img_cartoon = make_cartoon(img_original)
    display_image(img_cartoon, cartoon_panel)

def save_sketch():
    if img_sketch is not None:
        path = os.path.join(DOWNLOAD_PATH, "pencil_sketch.png")
        cv2.imwrite(path, img_sketch)
        messagebox.showinfo("Saved", "Sketch Saved!")
    else:
        messagebox.showerror("Error","Generate Sketch First!")

def save_cartoon():
    if img_cartoon is not None:
        path = os.path.join(DOWNLOAD_PATH, "cartoon_image.png")
        cv2.imwrite(path, img_cartoon)
        messagebox.showinfo("Saved","Illustration Saved!")
    else:
        messagebox.showerror("Error","Generate Illustration First!")

def display_image(img, panel, gray=False):
    if gray:
        img = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
    else:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = cv2.resize(img, (300,300))
    im = ImageTk.PhotoImage(Image.fromarray(img))
    panel.config(image=im)
    panel.image = im

# ---------- UI Layout ----------
Label(root, text="AI Pencil Sketch & Illustration Generator",
      bg="#121212", fg="white", font=("Segoe UI", 24, "bold")).pack(pady=10)

Button(root, text="Upload Image", command=upload_image, bg="#00bcd4", fg="white", font=("Segoe UI",12,"bold")).pack(pady=5)

btn_frame = Frame(root, bg="#121212")
btn_frame.pack(pady=5)

Button(btn_frame, text="Generate Pencil Sketch", command=generate_sketch, bg="#4caf50", fg="white", font=("Segoe UI",12)).grid(row=0, column=0, padx=10)
Button(btn_frame, text="Generate Illustration", command=generate_cartoon, bg="#ff9800", fg="white", font=("Segoe UI",12)).grid(row=0, column=1, padx=10)

img_frame = Frame(root, bg="#121212")
img_frame.pack(pady=15)

Label(img_frame, text="Original", bg="#121212", fg="white", font=("Segoe UI",14)).grid(row=0,column=0)
Label(img_frame, text="Pencil Sketch", bg="#121212", fg="white", font=("Segoe UI",14)).grid(row=0,column=1)
Label(img_frame, text="Illustration", bg="#121212", fg="white", font=("Segoe UI",14)).grid(row=0,column=2)

original_panel = Label(img_frame, bg="#333")
original_panel.grid(row=1,column=0,padx=20)

sketch_panel = Label(img_frame, bg="#333")
sketch_panel.grid(row=1,column=1,padx=20)

cartoon_panel = Label(img_frame, bg="#333")
cartoon_panel.grid(row=1,column=2,padx=20)

save_frame = Frame(root, bg="#121212")
save_frame.pack(pady=10)

Button(save_frame, text="Download Sketch", command=save_sketch, bg="#2196f3", fg="white", font=("Segoe UI",11)).grid(row=0,column=0,padx=20)
Button(save_frame, text="Download Illustration", command=save_cartoon, bg="#9c27b0", fg="white", font=("Segoe UI",11)).grid(row=0,column=1,padx=20)

root.mainloop()
