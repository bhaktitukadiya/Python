import tkinter as tk
from tkinter import messagebox

root=tk.Tk()
root.title("Show Info")
root.geometry("400x350")

lbl1=tk.Label(root,text="Username")
lbl1.pack()

txt_username=tk.Entry(root)
txt_username.pack()

em=tk.Label(root,text="Username")
em.pack()

em=tk.Entry(root)
em.pack()

passw=tk.Label(root,text="Username")
passw.pack()

txt_pass=tk.Entry(root)
txt_pass.pack()

btn=tk.Button(root,text="Submit",
              command=lambda:messagebox.showinfo(
                  "User Info","Username: "+txt_username.get()+"\nEmail: "+em.get()+"\nPassword: "+txt_pass.get()))
btn.pack(pady=20)

root.mainloop()