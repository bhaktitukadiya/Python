from tkinter import *

root=Tk()
root.title("Check Box with StringVar")
root.geometry("400x300")

var1=StringVar()
var2=StringVar()
var3=StringVar()

Checkbutton(root,text="Python",variable=var1,onvalue="Python",offvalue="").pack()
Checkbutton(root,text="Asp.Net",variable=var2,onvalue="Asp.Net",offvalue="").pack()
Checkbutton(root,text="Java",variable=var3,onvalue="Java",offvalue="").pack()
def check():
    selected=[]
    if var1.get() == "Python":
        selected.append(var1.get())
    if var2.get() == "Asp.Net":
        selected.append(var2.get())
    if var3.get() == "Java":
        selected.append(var3.get())
    lbl.config(text="Selected options: " + ", ".join(selected)) 

btn=Button(root,text="Check",command=check).pack()
lbl=Label(root,text="")
lbl.pack()
root.mainloop()