import tkinter as tk
from tkinter import messagebox as mb

def Show_Student_Form():
   top=tk.Toplevel(root)
   top.title("Student Registration Form")
   top.geometry("450x400")
   top.resizable(False,False)
   card=tk.Frame(top,bg="pink")
   card.pack(padx=20,pady=30)

   lbl=tk.Label(card,text="Student Registration Form",
                bg="pink",
                font=("sago UI",20,"bold"),
                fg="black"
                ).grid(row=0,column=0,columnspan=2,pady=20) 
   lbl=tk.Label(card,text="Name",
                bg="pink",
                font=("sago UI",15,"bold"),
                fg="black"
                ).grid(row=1,column=0)
   ent=tk.Entry(card,width=30).grid(row=1,column=1)

   top.mainloop()

root=tk.Tk()
root.title("Top MessageBox ")
root.geometry("380x300")
root.resizable(False,False)

def show():
   re= mb.askyesno("Student Registration Form",
                   "Do you want to register for the course ?")
   if re:
      Show_Student_Form()


btn=tk.Button(root,text="Show Student Registration Form",
              bg="blue",
              font=("sago UI",15,"bold"),
              fg="White",
              command=show
              ).pack(padx=20,pady=20)
root.mainloop()