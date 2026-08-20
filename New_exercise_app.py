import  tkinter as tk

win = tk.Tk()
win.title("Forearm strenthner")
win.geometry("550x600")

def Labelx(x):
    lab = tk.Label(win,text=f"Your Rank is: {x}",fg="black",font=("Impact",15))
    lab.pack()

def gripp(day,times):
    if day <=3 or times <= 5:
        Labelx("Rank 1: Base")

    elif day <= 10 or times <= 13:
        Labelx("Rank 2: Times 10x")

    elif day <= 23 or times <= 20:
        Labelx("Rank 3: Gripper Times 20x")

    elif day <= 51 or times <= 53:
        Labelx("Rank 4: Master Gripper")

    elif day <= 99 and times <= 85:
        Labelx("Rank 5: Semi Super Gripper")

    elif day <= 149 and times <= 145:
        Labelx("Rank 6: Super Strenthner")


gripp(100,10)      # 25May 2025


gripp(161, 50)    # 22 Augusst


gripp(180,  7)        # 27 sep

win.mainloop()
