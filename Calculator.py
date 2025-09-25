from tkinter import TkVersion

from tkinter import *

def button_press(num):
    pass

def equals():
    pass

def clear():
    pass

window = Tk()
window.title("Background Color")
window.configure(bg="gray")
window.title("Calculator")
window.geometry("500x550")


equation_text = ""

equation_label = StringVar()

label = Label(window,textvariable=equation_label, font=('consoles',20), bg="white", width=24, height=2)
label.pack()

frame = Frame(window)
frame.pack()

button1 = Button(frame, text=1, height=3, width=6, font=35)
button1.grid(row=0, column=0)

button2 = Button(frame, text=2, height=3, width=6, font=35)
button2.grid(row=0, column=1)

button3 = Button(frame, text=3, height=3, width=6, font=35)
button3.grid(row=0, column=2)

button4 = Button(frame, text=4, height=3, width=6, font=35)
button4.grid(row=1, column=0)

button5 = Button(frame, text=5, height=3, width=6, font=35)
button5.grid(row=1, column=1)

button6 = Button(frame, text=6, height=3, width=6, font=35)
button6.grid(row=1, column=2)

button7 = Button(frame, text=7, height=3, width=6, font=35)
button7.grid(row=2, column=0)

button8 = Button(frame, text=8, height=3, width=6, font=35)
button8.grid(row=2, column=1)

button9 = Button(frame, text=9, height=3, width=6, font=35)
button9.grid(row=2, column=2)

button0 = Button(frame, text=0, height=3, width=6, font=35)
button0.grid(row=3, column=0)

divide = Button(frame, text='/', height=3, width=6, font=35)
divide.grid(row=0, column=3)

multiply = Button(frame, text='*', height=3, width=6, font=35)
multiply.grid(row=1, column=3)

minus = Button(frame, text='-', height=3, width=6, font=35)
minus.grid(row=2, column=3)

plus = Button(frame, text='+', height=3, width=6, font=35)
plus.grid(row=3, column=3)

equal = Button(frame, text='=', height=3, width=6, font=35)
equal.grid(row=3, column=2)

decimal = Button(frame, text='.', height=3, width=6, font=35)
decimal.grid(row=3, column=1)

clear = Button(frame, text='C', height=3, width=6, font=35)
clear.grid(row=4,)

window.mainloop()