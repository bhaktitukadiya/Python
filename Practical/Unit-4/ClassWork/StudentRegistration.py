import tkinter as tk
from tkinter import messagebox

root=tk.Tk()
root.title("Student Registration")
root.geometry("600x600")
root.resizable(False,False)
root.configure(bg="#CBD4DD")

def show_data():
    name=ent_name.get()
    gender=gen.get()
    message="Name: "+name+"\nGender: "+gender
    messagebox.showinfo("Student Information",message)

lbl_name=tk.Label(root,text="Name",bg="#CBD4DD")
lbl_name.pack(pady=10,anchor="w")
ent_name=tk.Entry(root)
ent_name.pack(pady=10,anchor="w")

lbl_gender=tk.Label(root,text="Gender",bg="#CBD4DD")
lbl_gender.pack(pady=10,anchor="w")

gen=tk.StringVar()
gen.set("Female")

def check_gen():
    print(gen.get())

ent_gender=tk.Radiobutton(root,text="Male",variable=gen,value="Male",command=check_gen)
ent_gender.pack(pady=10,anchor="w")
ent_gender=tk.Radiobutton(root,text="Female",variable=gen,value="Female",command=check_gen)
ent_gender.pack(pady=10,anchor="w")

btn_submit=tk.Button(root,text="Submit",command=show_data)
btn_submit.pack(pady=10,anchor="w")

root.mainloop()