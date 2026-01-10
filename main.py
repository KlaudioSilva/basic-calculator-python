# =========================================
# * M Y  P Y T H O N  C A L C U L A T O R *
# =========================================
# * Coding by Klaudio Silva               *
# * Github: github.com/KlaudioSilva       *
# =========================================

# This is my clone of the Windows 10 Calculator. It's still a basic version and doesn't look very similar.
# The code is in some places not very good sadly, I will be updating this so be on the
# look out for new versions!

import tkinter as tk
import math

memory = 0.0

# =======================================
# colors
# =======================================

BG_COLOR = "#1e1e1e"
DISPLAY_COLOR = "#2d2d2d"
NUMBER_COLOR = "#3c3c3c"
OPERATOR_COLOR = "#4f4f4f"
EQUALS_COLOR = "#0078d7"
TXT_COLOR = "#ffffff"

DISPLAY_FONT = ("Segoe UI", 22)
BTN_FONT = ("Segoe UI", 14)


# =======================================
# main window
# =======================================

window = tk.Tk()
window.title('Calculator Python v.1')
window.geometry('340x530')
window.resizable(False, False)
window.configure(bg=BG_COLOR)


# =======================================
# display
# =======================================

display = tk.Entry(window, font=('Arial', 20), bd=10, justify='right')
display.pack(fill='both', padx=10, pady=10)

display.configure(
    bg=DISPLAY_COLOR,
    fg=TXT_COLOR,
    insertbackground=TXT_COLOR
)


# =======================================
# state variables
# =======================================

first_number = None
operator = None
new_number = True


# =======================================
# functions
# =======================================

def click_number(number):
    global new_number
    
    if new_number:
        display.delete(0, tk.END)
        display.insert(0, number)
        new_number = False
    else:
        display.insert(tk.END, number)

def click_operator(op):
    global first_number, operator, new_number

    if display.get() == '':
        return

    first_number = float(display.get())
    operator = op
    new_number = True

def calcule():
    global first_number, operator, new_number

    if operator is None or display.get() == '':
        return

    second_number = float(display.get())

    if operator == '+':
        result = first_number + second_number
    elif operator == '-':
        result = first_number - second_number
    elif operator == '*':
        result = first_number * second_number
    elif operator == '/':
        if second_number == 0:
            display.delete(0, tk.END)
            display.insert(0, 'ERROR')
            return
        result = first_number / second_number

    display.delete(0, tk.END)

    #remove .0 quando o resultado é inteiro
    if result.is_integer():
        display.insert(0, int(result))
    else:
        display.insert(0, result)

    new_number = True


def clear():
    global first_number, operator, new_number

    display.delete(0, tk.END)
    display.insert(0, "0")
    first_number = None
    operator = None
    new_number = True


def delete_last():
    global new_number

    if new_number:
        return
    
    txt = display.get()

    if len(txt) <= 1:
        display.delete(0, tk.END)
        display.insert(0, '0')
        new_number = True
    else:
        display.delete(len(txt) - 1, tk.END)


def clear_entry():
    global new_number

    display.delete(0, tk.END)
    display.insert(0, '0')
    new_number = True


def percent():
    global first_number, operator, new_number

    if operator is None or display.get() == '':
        return
    
    actual_value = float(display.get())

    if operator in ('+', '-'):
        result = first_number * (actual_value / 100)
    elif operator in ('*', '/'):
        result = actual_value / 100
    else:
        return
    
    display.delete(0, tk.END)

    if result.is_integer():
        display.insert(0, int(result))
    else:
        display.insert(0, result)

    new_number = True


def key_pressed(event):
    key = event.keysym
    character = event.char

    # number (0... 9)
    if character.isdigit():
        click_number(character)

    # operators
    elif character in '+-*/':
        click_operator(character)

    # decimal point (',' or '.')
    elif character in ('.', ','):
        click_number('.')

    # Enter = calcule
    elif key == 'Return':
        calcule()

    # backspace = delete last digit
    elif key == 'BackSpace':
        delete_last()

    # percent
    elif character == '%':
        percent()


def memory_clear():
    global memory
    memory = 0.0


def memory_recall():
    global memory, new_number

    display.delete(0, tk.END)

    if memory.is_integer():
        display.insert(0, int(memory))
    else:
        display.insert(0, memory)

    new_number = True


def memory_add():
    global memory, new_number
    memory += float(display.get())
    new_number = True


def memory_subtract():
    global memory, new_number
    memory -= float(display.get())
    new_number = True


def change_signal():
    global new_number

    value = float(display.get())
    value = -value

    display.delete(0, tk.END)

    if value.is_integer():
        display.insert(0, int(value))
    else:
        display.insert(0, value)

    new_number = True


def invert():               # ATENTION → 'number / 0' (division for zero) is an error
    global new_number

    value = float(display.get())

    if value == 0:
        return              # not error
    
    result = 1 / value
    
    display.delete(0, tk.END)

    if result.is_integer():
        display.insert(0, int(result))
    else:
        display.insert(0, result)

    new_number = True


def squared():
    global new_number

    value = float(display.get())
    result = value ** 2

    display.delete(0, tk.END)

    if result.is_integer():
        display.insert(0, int(result))
    else:
        display.insert(0, result)

    new_number = True


def square_root():
    global new_number

    value = float(display.get())

    if value < 0:
        return              # not error
    
    result = math.sqrt(value)

    display.delete(0, tk.END)

    if result.is_integer():
        display.insert(0, result)

    new_number

# =======================================
# frame buttons
# =======================================

frame = tk.Frame(window)
frame.pack()
frame.configure(bg=BG_COLOR)


# =======================================
# buttons
# =======================================

for widget in frame.winfo_children():
    widget.destroy()

buttons = [
    ('±', change_signal),
    ('¹/ᵪ', invert),
    ('x²', squared),
    ('√ᵪ', square_root),

    ('MC', memory_clear),
    ('MR', memory_recall),
    ('M+', memory_add),
    ('M-', memory_subtract),

    ('%', percent),
    ('CE', clear_entry),
    ('C', clear),
    ('⌫', delete_last),

    ('7', lambda: click_number('7')),
    ('8', lambda: click_number('8')),
    ('9', lambda: click_number('9')),
    ('÷', lambda: click_operator('/')),

    ('4', lambda: click_number('4')),
    ('5', lambda: click_number('5')),
    ('6', lambda: click_number('6')),
    ('x', lambda: click_operator('*')),

    ('1', lambda: click_number('1')),
    ('2', lambda: click_number('2')),
    ('3', lambda: click_number('3')),
    ('-', lambda: click_operator('-')),

    ('0', lambda: click_number('0')),
    ('.', lambda: click_number('.')),
    ('=', calcule),
    ('+', lambda: click_operator('+'))
]

line = 0
columm = 0

for txt, comand in buttons:

    #button color by type
    if txt == '=':
        color = EQUALS_COLOR
    elif txt in '+-x÷':
        color = OPERATOR_COLOR
    elif txt in ('CE', 'C', '%', '⌫'):
        color = '#6b6b6b'
    elif txt in ('MC', 'MR', 'M+', 'M-'):
        color = '#4a4a4a'
    elif txt in ('±', '¹/ᵪ', 'x²', '√ᵪ'):
        color = '#4a4a4a'
    else:
        color = NUMBER_COLOR

    tk.Button(
        frame,
        text=txt,
        font=BTN_FONT,
        width=7,
        height=2,
        bg=color,
        fg=TXT_COLOR,
        activebackground=color,
        activeforeground=TXT_COLOR,
        bd=0,
        command=comand
    ).grid(row=line, column=columm, padx=2, pady=2, sticky='nsew')

    columm += 1
    if columm > 3:
        columm = 0
        line += 1

for i in range(4):
    frame.columnconfigure(i, weight=1)

for i in range(5):
    frame.rowconfigure(i, weight=1)


# active number keypad
window.bind('<Key>', key_pressed)

# set focus
window.focus_set()

# =======================================
# loop
# =======================================

window.mainloop()
