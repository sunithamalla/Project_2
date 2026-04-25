from tkinter import *
import math

# -----------------------------
# SAFE FUNCTIONS
# -----------------------------
safe_dict = {
    "sin": lambda x: math.sin(math.radians(x)),
    "cos": lambda x: math.cos(math.radians(x)),
    "tan": lambda x: math.tan(math.radians(x)),
    "cot": lambda x: 1 / math.tan(math.radians(x)),
    "log": math.log10,
    "ln": math.log,
    "sqrt": math.sqrt,
    "abs": abs,
    "pi": math.pi,
    "e": math.e,
    "cbrt": lambda x: x**(1/3) if x >= 0 else -((-x)**(1/3)),
}

# -----------------------------
# GLOBALS
# -----------------------------
calc_operator = ""
history = []

# -----------------------------
# FUNCTIONS
# -----------------------------
def button_click(char):
    global calc_operator
    calc_operator += str(char)
    text_input.set(calc_operator)

def button_clear_all():
    global calc_operator
    calc_operator = ""
    text_input.set("")

def button_delete():
    global calc_operator
    calc_operator = calc_operator[:-1]
    text_input.set(calc_operator)

def format_result(result):
    try:
        result = float(result)
        if abs(result - round(result)) < 1e-10:
            return str(int(round(result)))
        return f"{result:.6g}"
    except:
        return str(result)

def safe_eval(expression):
    try:
        result = eval(expression, {"__builtins__": None}, safe_dict)
        return format_result(result)
    except:
        return "ERROR"

def button_equal():
    global calc_operator
    expression = calc_operator
    result = safe_eval(calc_operator)

    if result != "ERROR":
        history.append(f"{expression} = {result}")

    calc_operator = result if result != "ERROR" else ""
    text_input.set(result)

def fact_func():
    global calc_operator
    try:
        value = float(calc_operator)
        if value < 0 or not value.is_integer():
            raise ValueError
        result = format_result(math.factorial(int(value)))
    except:
        result = "ERROR"

    calc_operator = result if result != "ERROR" else ""
    text_input.set(result)

def percent():
    global calc_operator
    try:
        value = float(calc_operator)
        result = format_result(value / 100)
    except:
        result = "ERROR"

    calc_operator = result if result != "ERROR" else ""
    text_input.set(result)

def key_input(event):
    key = event.keysym
    char = event.char

    if char in "0123456789+-*/().%":
        button_click(char)
    elif key == "Return":
        button_equal()
    elif key == "BackSpace":
        button_delete()
    elif key == "Escape":
        button_clear_all()

# -----------------------------
# HISTORY WINDOW
# -----------------------------
def show_history():
    win = Toplevel(tk_calc)
    win.title("History")
    win.geometry("350x400")
    win.configure(bg="#FCE4EC")

    Label(win, text="Calculation History",
          font=("Arial", 14, "bold"),
          bg="#FCE4EC").pack(pady=10)

    text_box = Text(win, font=("Arial", 14))
    text_box.pack(expand=True, fill=BOTH, padx=10, pady=10)

    if not history:
        text_box.insert(END, "No history yet")
    else:
        for item in history:
            text_box.insert(END, item + "\n")

    text_box.config(state=DISABLED)

# -----------------------------
# UI SETUP
# -----------------------------
tk_calc = Tk()
tk_calc.configure(bg="#FDFBFB")
tk_calc.title("Scientific Calculator")

# 🔥 FORCE TIGHT COLUMN LAYOUT
for i in range(9):
    tk_calc.grid_rowconfigure(i, weight=1)

for j in range(5):
    tk_calc.grid_columnconfigure(j, weight=1, uniform="col")

text_input = StringVar()

Entry(
    tk_calc,
    font=('Arial', 27, 'bold'),
    textvariable=text_input,
    bd=0,
    bg="#FFFFFF",
    fg="#000",
    justify='right'
).grid(columnspan=5, padx=2, pady=5, sticky="ew")

# -----------------------------
# BUTTON DESIGN
# -----------------------------
def round_rect(canvas, x1, y1, x2, y2, r=18, **kwargs):
    canvas.create_rectangle(x1+r, y1, x2-r, y2, **kwargs)
    canvas.create_rectangle(x1, y1+r, x2, y2-r, **kwargs)
    canvas.create_oval(x1, y1, x1+2*r, y1+2*r, **kwargs)
    canvas.create_oval(x2-2*r, y1, x2, y1+2*r, **kwargs)
    canvas.create_oval(x1, y2-2*r, x1+2*r, y2, **kwargs)
    canvas.create_oval(x2-2*r, y2-2*r, x2, y2, **kwargs)

def pill_button(parent, text, row, col, w, h, color, command):
    canvas = Canvas(parent, width=w, height=h, bg=parent["bg"], highlightthickness=0)
    canvas.grid(row=row, column=col, padx=0, pady=0, sticky="nsew")

    round_rect(canvas, 1, 1, w-1, h-1, r=18, fill=color, outline="")
    canvas.create_text(w/2, h/2, text=text, font=('Arial', 15, 'bold'))
    canvas.bind("<Button-1>", lambda e: command())

# -----------------------------
# SMALLER BUTTONS (TIGHT GRID)
# -----------------------------
W, H = 85, 65

# Row 1
pill_button(tk_calc, "abs", 1, 0, W, H, "#675D60", lambda: button_click('abs('))
pill_button(tk_calc, "mod", 1, 1, W, H, "#675D60", lambda: button_click('%'))
pill_button(tk_calc, "div", 1, 2, W, H, "#675D60", lambda: button_click('//'))
pill_button(tk_calc, "x!", 1, 3, W, H, "#675D60", fact_func)
pill_button(tk_calc, "e", 1, 4, W, H, "#675D60", lambda: button_click('e'))

# Row 2
pill_button(tk_calc, "sin", 2, 0, W, H, "#675D60", lambda: button_click('sin('))
pill_button(tk_calc, "cos", 2, 1, W, H, "#675D60", lambda: button_click('cos('))
pill_button(tk_calc, "tan", 2, 2, W, H, "#675D60", lambda: button_click('tan('))
pill_button(tk_calc, "cot", 2, 3, W, H, "#675D60", lambda: button_click('cot('))
pill_button(tk_calc, "log", 2, 4, W, H, "#675D60", lambda: button_click('log('))

# Row 3
pill_button(tk_calc, "π", 3, 4, W, H, "#675D60", lambda: button_click('pi'))
pill_button(tk_calc, "x²", 3, 0, W, H, "#675D60", lambda: button_click('**2'))
pill_button(tk_calc, "x³", 3, 1, W, H, "#675D60", lambda: button_click('**3'))
pill_button(tk_calc, "x^n", 3, 2, W, H, "#675D60", lambda: button_click('**('))
pill_button(tk_calc, "x⁻¹", 3, 3, W, H, "#675D60", lambda: button_click('**(-1)'))

# Row 4
pill_button(tk_calc, "√", 4, 0, W, H, "#675D60", lambda: button_click('sqrt('))
pill_button(tk_calc, "∛", 4, 1, W, H, "#675D60", lambda: button_click('cbrt('))
pill_button(tk_calc, "(", 4, 2, W, H, "#675D60", lambda: button_click('('))
pill_button(tk_calc, ")", 4, 3, W, H, "#675D60", lambda: button_click(')'))
pill_button(tk_calc, "10^x", 4, 4, W, H, "#675D60", lambda: button_click('10**'))

# Row 5
pill_button(tk_calc, "7", 5, 0, W, H, "#B2DFDB", lambda: button_click('7'))
pill_button(tk_calc, "8", 5, 1, W, H, "#B2DFDB", lambda: button_click('8'))
pill_button(tk_calc, "9", 5, 2, W, H, "#B2DFDB", lambda: button_click('9'))
pill_button(tk_calc, "DEL", 5, 3, W, H, "#F48FB1", button_delete)
pill_button(tk_calc, "AC", 5, 4, W, H, "#F48FB1", button_clear_all)

# Row 6
pill_button(tk_calc, "4", 6, 0, W, H, "#B2DFDB", lambda: button_click('4'))
pill_button(tk_calc, "5", 6, 1, W, H, "#B2DFDB", lambda: button_click('5'))
pill_button(tk_calc, "6", 6, 2, W, H, "#B2DFDB", lambda: button_click('6'))
pill_button(tk_calc, "*", 6, 3, W, H, "#B2DFDB", lambda: button_click('*'))
pill_button(tk_calc, "/", 6, 4, W, H, "#B2DFDB", lambda: button_click('/'))

# Row 7
pill_button(tk_calc, "1", 7, 0, W, H, "#B2DFDB", lambda: button_click('1'))
pill_button(tk_calc, "2", 7, 1, W, H, "#B2DFDB", lambda: button_click('2'))
pill_button(tk_calc, "3", 7, 2, W, H, "#B2DFDB", lambda: button_click('3'))
pill_button(tk_calc, "+", 7, 3, W, H, "#B2DFDB", lambda: button_click('+'))
pill_button(tk_calc, "-", 7, 4, W, H, "#B2DFDB", lambda: button_click('-'))

# Row 8
pill_button(tk_calc, "0", 8, 0, W, H, "#B2DFDB", lambda: button_click('0'))
pill_button(tk_calc, ".", 8, 1, W, H, "#B2DFDB", lambda: button_click('.'))
pill_button(tk_calc, "%", 8, 2, W, H, "#B2DFDB", percent)
pill_button(tk_calc, "=", 8, 3, W, H, "#80CBC4", button_equal)
pill_button(tk_calc, "HIST", 8, 4, W, H, "#CE93D8", show_history)

tk_calc.bind("<Key>", key_input)
tk_calc.mainloop()