import tkinter as tk

cal = tk.Tk()
cal.title("Hellow world")

x = int()
def Show():
    lab = tk.Label(text= x,font=("Impact",13))
    lab.pack()

a = int(input("Enter the number:   "))
b = int(input("Enter the seciond number:   "))

x = a + b
Show()

cal.mainloop()
