from tkinter import *
from tkinter import filedialog, colorchooser
from PIL import Image, ImageTk, ImageGrab

root = Tk()
root.title("Digital Whiteboard Pro")
root.geometry("1300x750")

# ---------------- State ----------------
current_tool = "pen"
current_color = "black"
pen_size = 4
eraser_size = 20
image_refs = []

canvas = Canvas(root, bg="white")
canvas.place(x=240, y=0, width=1060, height=750)

drag_item = None
last_x = last_y = 0

# ---------------- Tool Select ----------------
def set_tool(tool):
    global current_tool
    current_tool = tool

# ---------------- Drawing ----------------
def start_draw(e):
    global last_x, last_y
    if current_tool in ["pen","eraser"]:
        last_x, last_y = e.x, e.y

def draw(e):
    global last_x, last_y
    if current_tool == "pen":
        canvas.create_line(last_x,last_y,e.x,e.y,fill=current_color,width=pen_size,capstyle=ROUND,smooth=True)
        last_x,last_y = e.x,e.y
    elif current_tool == "eraser":
        canvas.create_line(last_x,last_y,e.x,e.y,fill="white",width=eraser_size,capstyle=ROUND,smooth=True)
        last_x,last_y = e.x,e.y

canvas.bind("<Button-1>", start_draw)
canvas.bind("<B1-Motion>", draw)

# ---------------- Image Upload & Drag ----------------
def upload_image():
    path = filedialog.askopenfilename()
    if path:
        img = Image.open(path)
        img.thumbnail((300,300))
        tk_img = ImageTk.PhotoImage(img)
        image_refs.append(tk_img)
        canvas.create_image(200,200,image=tk_img,tags="img")

def start_drag(e):
    global drag_item
    if current_tool == "move":
        drag_item = canvas.find_closest(e.x,e.y)

def drag(e):
    if drag_item and current_tool == "move":
        canvas.coords(drag_item, e.x, e.y)

canvas.tag_bind("img","<Button-1>", start_drag)
canvas.tag_bind("img","<B1-Motion>", drag)

# ---------------- Text Tool ----------------
def select_text_tool():
    set_tool("text")

def start_text(e):
    if current_tool == "text":
        entry = Entry(root, font=("Segoe UI",18))
        entry.place(x=e.x+240,y=e.y)
        entry.focus()
        def done(event=None):
            canvas.create_text(e.x,e.y,text=entry.get(),fill=current_color,font=("Segoe UI",18))
            entry.destroy()
        entry.bind("<Return>",done)

canvas.bind("<Button-3>", start_text)

# ---------------- Save & Reset ----------------
def reset_board():
    canvas.delete("all")

def save_board():
    x = root.winfo_rootx()+canvas.winfo_x()
    y = root.winfo_rooty()+canvas.winfo_y()
    x2 = x + canvas.winfo_width()
    y2 = y + canvas.winfo_height()
    ImageGrab.grab().crop((x,y,x2,y2)).save("whiteboard.png")

# ---------------- Sidebar ----------------
sidebar = Frame(root,bg="#222")
sidebar.place(x=0,y=0,width=240,height=750)

Label(sidebar,text="TOOLS",bg="#222",fg="white",font=("Segoe UI",18,"bold")).pack(pady=15)

Button(sidebar,text="Pen",command=lambda:set_tool("pen")).pack(fill="x",padx=15)
Scale(sidebar,from_=1,to=20,orient=HORIZONTAL,label="Pen Size",
      command=lambda v:globals().update(pen_size=int(v))).pack(fill="x",padx=15)

Button(sidebar,text="Eraser",command=lambda:set_tool("eraser")).pack(fill="x",padx=15)
Scale(sidebar,from_=10,to=50,orient=HORIZONTAL,label="Eraser Size",
      command=lambda v:globals().update(eraser_size=int(v))).pack(fill="x",padx=15)

Button(sidebar,text="Choose Color",command=lambda:choose_color()).pack(fill="x",padx=15)
Button(sidebar,text="Text Tool",command=select_text_tool).pack(fill="x",padx=15)
Button(sidebar,text="Move Images",command=lambda:set_tool("move")).pack(fill="x",padx=15)
Button(sidebar,text="Upload Image",command=upload_image).pack(fill="x",padx=15)

Button(sidebar,text="Save Board",command=save_board).pack(fill="x",padx=15,pady=5)
Button(sidebar,text="Reset Board",command=reset_board).pack(fill="x",padx=15,pady=5)

def choose_color():
    global current_color
    c = colorchooser.askcolor()[1]
    if c:
        current_color = c

root.mainloop()
