import tkinter as tk

# =======================================
# main window
# =======================================

window = tk.Tk()
window.title('Calculator Python v.1')
window.geometry('300x400')
window.resizable(False, False)


# =======================================
# display
# =======================================

display = tk.Entry(window, font=('Arial', 20), bd=10, justify='right')
display.pack(fill='both', padx=10, pady=10)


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


# =======================================
# frame buttons
# =======================================

frame = tk.Frame(window)
frame.pack()


# =======================================
# buttons
# =======================================

buttons = [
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
    tk.Button(
        frame,
        text=txt,
        width=5,
        height=2,
        font=('Arial', 14),
        command=comand
    ).grid(row=line, column=columm, padx=5, pady=5)

    columm += 1
    if columm > 3:
        columm = 0
        line += 1


# =======================================
# button clear
# =======================================

tk.Button(
    window,
    text='C',
    font=('Arial', 14),
    command=clear
).pack(fill='both', padx=10, pady=5)


# =======================================
# loop
# =======================================

window.mainloop()