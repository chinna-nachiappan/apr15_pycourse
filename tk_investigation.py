#tk_inestgation

from tkinter import Frame, Tk, Button, messagebox

root = Tk()

root.geometry("600x400")
frm = Frame(root)

def on_click():
    print("clicked")
    messagebox.showinfo("Clicked", "You click the button")
    pass

btn = Button(root, text="Press Me", command=on_click)

btn.pack()


root.mainloop()

