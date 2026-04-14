from tkinter import *
import math as m

window = Tk()
window.title("Scientific Calculator")
window.geometry("400x600+470+20")
window.config(bg="gray11")
window.resizable(0, 0)
window.overrideredirect(1)

entry_string = StringVar()
entry = Entry(window, width=30, textvariable=entry_string, border=0, bg="gray25", fg="white", font=("Bahnschrift SemiBold", 25))
entry.grid(columnspan=4,pady=10, ipady=20, padx=5)  # Changed columnspan to 4 for 4 buttons per row

font_value = ("Calibri", 18)
dark_gray = "#211E1E"  # Dark gray background
active_dark_gray = "#040303"  # Dark gray background
orange = "DarkOrange1"  # Orange text
orange = "#FF6B02"  # Orange text
light_gray = "#404040"  # Slightly lighter for active state
white = "white"

# Function to create consistent buttons
def create_button(text, row, column,bg_color, fg_color, colspan=1, command=None):
    btn = Button(window, text=text, background=bg_color, foreground=fg_color, 
                 font=font_value, borderwidth=1, relief=SOLID,
                 activebackground=active_dark_gray, activeforeground=fg_color)
    btn.grid(row=row, column=column, sticky=E+W, ipady=5, padx=1, pady=1, columnspan=colspan)
    if command:
        btn.config(command=command)
    return btn

def clear():
    entry.delete(0, END)

def back():
    entry.delete(len(entry.get())-1, END)

def press(input):
    entry.insert(len(entry.get()), input)

def add(a, b):
    return float(a) + float(b)

def subtract(a, b):
    return float(a) - float(b)

def multiply(a, b):
    return float(a) * float(b)

def divide(a, b):
    return float(a) / float(b)

def expression_break(sign, expression):
    values = expression.split(sign, 1)
    return values

def scientific(expression):
    data = expression_break("(", expression)
    if data[0] == "sin":
        result = m.sin(float(data[1]))
    elif data[0] == "cos":
        result = m.cos(float(data[1]))
    elif data[0] == "tan":
        result = m.tan(float(data[1]))
    elif data[0] == "√":
        result = m.sqrt(float(data[1]))
    elif data[0] == "log":
        result = m.log10(float(data[1]))
    elif data[0] == "ln":
        result = m.log(float(data[1]))
    elif data[0] == "deg":
        result = m.degrees(float(data[1]))
    elif data[0] == "rad":
        result = m.radians(float(data[1]))
    elif data[0] == "fac":
        result = m.factorial(int(data[1]))
    return result

def equal():
    expression = entry.get()
    clear()
    try:
        if expression.find("(") > 0:
            result = scientific(expression)
        elif expression.find("+") > 0:
            values = expression_break("+", expression)
            result = add(values[0], values[1])
        elif expression.find("-") > 0:
            values = expression_break("-", expression)
            result = subtract(values[0], values[1])
        elif expression.find("*") > 0:
            values = expression_break("*", expression)
            result = multiply(values[0], values[1])
        elif expression.find("/") > 0:
            values = expression_break("/", expression)
            result = divide(values[0], values[1])
        elif expression.find("^") > 0:
            values = expression_break("^", expression)
            result = float(values[0]) ** float(values[1])
        elif expression.find("%") > 0:
            values = expression_break("%", expression)
            result = float(values[0]) % float(values[1])
        elif expression.find("e^") == 0:
            data = expression[2:]
            result = m.exp(float(data))
        elif expression.find("^2") > 0:
            data = expression.replace("^2", "")
            result = float(data) ** 2
        elif expression.find("^3") > 0:
            data = expression.replace("^3", "")
            result = float(data) ** 3
        
        entry.insert(0, result)

    except:
        entry.insert(0, "Error")


# Row 1 - Trigonometric Functions
btn_sin = create_button("sin", 1, 0, dark_gray, orange, colspan=1, command=lambda: press("sin("))
btn_cos = create_button("cos", 1, 1, dark_gray, orange, colspan=1, command=lambda: press("cos("))
btn_tan = create_button("tan", 1, 2, dark_gray, orange, colspan=1, command=lambda: press("tan("))
btn_sqrt = create_button("√", 1, 3, dark_gray, orange, colspan=1, command=lambda: press("√(")) 

# Row 2 - Logarithmic Functions
btn_log = create_button("log", 2, 0, dark_gray, orange, colspan=1, command=lambda: press("log("))
btn_ln = create_button("ln", 2, 1, dark_gray, orange, colspan=1, command=lambda: press("ln("))
btn_deg = create_button("deg", 2, 2, dark_gray, orange, colspan=1, command=lambda: press("deg("))
btn_rad = create_button("rad", 2, 3, dark_gray, orange, colspan=1, command=lambda: press("rad("))

# Row 3 - Mathematical Functions
btn_fac = create_button("x!", 3, 0, dark_gray, orange, colspan=1, command=lambda: press("fac("))  
btn_pow = create_button("x^y", 3, 1, dark_gray, orange, colspan=1, command=lambda: press("^"))  
btn_rem = create_button("%", 3, 2, dark_gray, orange, colspan=1, command=lambda: press("%"))  
btn_pi = create_button("π", 3, 3, dark_gray, orange, colspan=1, command=lambda: press("3.142")) 

# Row 4 - Additional Functions
btn_exp = create_button("x³", 4, 0, dark_gray, orange, colspan=1, command=lambda: press("^3"))  
btn_square = create_button("x²", 4, 1, dark_gray, orange, colspan=1, command=lambda: press("^2")) 
btn_cube = create_button("C", 4, 2, active_dark_gray, orange, colspan=1, command=clear)  
btn_backspace = create_button("⌫", 4, 3, active_dark_gray, orange, colspan=1, command=back)  # backspace

# Row 6 - Basic Operations
btn_7 = create_button("7", 5, 0, dark_gray, orange, colspan=1, command=lambda: press("7"))
btn_8 = create_button("8", 5, 1, dark_gray, orange, colspan=1, command=lambda: press("8"))
btn_9 = create_button("9", 5, 2, dark_gray, orange, colspan=1, command=lambda: press("9"))
btn_div = create_button("+", 5, 3, active_dark_gray, orange, colspan=1, command=lambda: press("+"))

# Row 7 - Basic Operations
btn_4 = create_button("4", 6, 0, dark_gray, orange, colspan=1, command=lambda: press("4"))
btn_5 = create_button("5", 6, 1, dark_gray, orange, colspan=1, command=lambda: press("5"))
btn_6 = create_button("6", 6, 2, dark_gray, orange, colspan=1, command=lambda: press("6"))
btn_mul = create_button("/", 6, 3, active_dark_gray, orange, colspan=1, command=lambda: press("/"))

# Row 8 - Basic Operations
btn_1 = create_button("1", 7, 0, dark_gray, orange, colspan=1, command=lambda: press("1"))
btn_2 = create_button("2", 7, 1, dark_gray, orange, colspan=1, command=lambda: press("2"))
btn_3 = create_button("3", 7, 2, dark_gray, orange, colspan=1, command=lambda: press("3"))
btn_sub = create_button("*", 7, 3, active_dark_gray, orange, colspan=1, command=lambda: press("*"))

# Row 5 - Control Buttons
btn_dot = create_button(".", 8, 0, dark_gray, orange, colspan=1, command=lambda: press("."))
btn_0 = create_button("0", 8, 1, dark_gray, orange, colspan=1, command=lambda: press("0"))
btn_clear = create_button("e^x", 8, 2, dark_gray, orange, colspan=1, command=lambda: press("e^"))  
btn_add = create_button("-", 8, 3, active_dark_gray, orange, colspan=1, command=lambda: press("-"))

# Row 9 - Basic Operations
btn_equals = create_button("=", 9, 0, orange, white, colspan=3, command=equal)  
btn_exit = create_button("Close", 9, 3, active_dark_gray, orange, colspan=1, command=window.destroy) 


# Configure grid columns to expand equally
for i in range(4):
    window.grid_columnconfigure(i, weight=1)

# Configure grid rows to expand
for i in range(10):
    window.grid_rowconfigure(i, weight=1)

mainloop()