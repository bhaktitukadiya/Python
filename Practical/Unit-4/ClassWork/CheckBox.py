from tkinter import *
root=Tk()
root.title("Check Box")
root.geometry("400x300")
var1=IntVar()
var2=IntVar()
var3=IntVar()

Checkbutton(root,text="Python",variable=var1).pack()
Checkbutton(root,text="Asp.Net",variable=var2).pack()
Checkbutton(root,text="Java",variable=var3).pack()

def check():
    selected=[]
    if var1.get() == 1:
        selected.append("Python")
    if var2.get() == 1:
        selected.append("Asp.Net")
    if var3.get() == 1:
        selected.append("Java")
    lbl.config(text="Selected options: " + ", ".join(selected)) 

btn=Button(root,text="Check",command=check).pack()
lbl=Label(root,text="")
lbl.pack()
root.mainloop()
    