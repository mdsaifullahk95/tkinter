import tkinter as tk
from simpleeval import simple_eval

print("Starting the GUI...")
result_active = False

root = tk.Tk()
root.title("Calculator")
root.geometry("400x500")

frame = tk.Frame(root)
frame.grid(row=0, column=0, sticky="nsew")

root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

for i in range(4):
    frame.columnconfigure(i, weight=1)

for i in range(5):
    frame.rowconfigure(i, weight=1)

def button_clicked(value = None):
    global result_active
    if result_active and str(value).isdigit():
        display_box.delete(0, tk.END)

    result_active = False

    display_box.insert(tk.END, value)

def clear_display():
    display_box.delete(0, tk.END)

def calculate():
    expression = display_box.get()
    global result_active
    result_active = True
    try:
        result = simple_eval(expression)
        display_box.delete(0, tk.END)
        display_box.insert(tk.END, result)
    except Exception as e:
        display_box.delete(0, tk.END)
        display_box.insert(tk.END, "Error")

def check_key_press(event):
    global result_active
    if event.char.isdigit() and result_active:
        display_box.delete(0, tk.END)
        result_active = False
        display_box.insert(tk.END, event.char)
    elif event.char in "+-*/" and result_active:
        result_active = False

display_box = tk.Entry(frame)
display_box.grid(row=0, column=0, columnspan=4, sticky="nsew")

button_1 = tk.Button(frame, text = "1", command = lambda: button_clicked(1))
button_2 = tk.Button(frame, text = "2", command = lambda: button_clicked(2))
button_3 = tk.Button(frame, text = "3", command = lambda: button_clicked(3))
button_4 = tk.Button(frame, text = "4", command = lambda: button_clicked(4))
button_5 = tk.Button(frame, text = "5", command = lambda: button_clicked(5))
button_6 = tk.Button(frame, text = "6", command = lambda: button_clicked(6))
button_7 = tk.Button(frame, text = "7", command = lambda: button_clicked(7))
button_8 = tk.Button(frame, text = "8", command = lambda: button_clicked(8))
button_9 = tk.Button(frame, text = "9", command = lambda: button_clicked(9))
button_0 = tk.Button(frame, text = "0", command = lambda: button_clicked(0))
button_add = tk.Button(frame, text = "+", command = lambda: button_clicked("+"))
button_subtract = tk.Button(frame, text = "-", command = lambda: button_clicked("-"))
button_multiply = tk.Button(frame, text = "*", command = lambda: button_clicked("*"))
button_divide = tk.Button(frame, text = "/", command = lambda: button_clicked("/"))
button_equal = tk.Button(frame, text = "=", command = lambda: calculate())
button_clear = tk.Button(frame, text = "Clear", command = lambda: clear_display())


button_1.grid(row=1, column=0, sticky="nsew")
button_2.grid(row=1, column=1, sticky="nsew")
button_3.grid(row=1, column=2, sticky="nsew")
button_4.grid(row=2, column=0, sticky="nsew")
button_5.grid(row=2, column=1, sticky="nsew")
button_6.grid(row=2, column=2, sticky="nsew")
button_7.grid(row=3, column=0, sticky="nsew")
button_8.grid(row=3, column=1, sticky="nsew")
button_9.grid(row=3, column=2, sticky="nsew")
button_0.grid(row=4, column=0, sticky="nsew")
button_add.grid(row=1, column=3, sticky="nsew")
button_subtract.grid(row=2, column=3, sticky="nsew")
button_multiply.grid(row=3, column=3, sticky="nsew")
button_divide.grid(row=4, column=3, sticky="nsew")
button_equal.grid(row=4, column=2, sticky="nsew")
button_clear.grid(row=4, column=1, sticky="nsew")

root.bind("<Return>", lambda event: calculate())
root.bind("<Key>", check_key_press)
root.bind("<Delete>", lambda event: clear_display())

display_box.focus_set()

root.mainloop()