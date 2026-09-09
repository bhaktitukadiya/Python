import tkinter as tk

root=tk.Tk()
root.title("Student Registration Form")
root.geometry("500x500")   
root.resizable(False,False)
root.configure(bg="#CBD4DD")

lbl=tk.Label(root,text="Student Registration Form",
             font=("Segoe UI",22,"bold"),
             fg="white",
             bg="#042648")
lbl.grid(row=0,column=0,columnspan=2,pady=10,sticky="ew")



name=tk.Label(root,text="Enter Name : ",
             font=("Segoe UI",11),
             fg="black",
             bg="white")
name.grid(row=1,column=0,pady=5,sticky="e")

name_entry=tk.Entry(root,bd=1,relief="solid",
             font=("Segoe UI",11),
             bg="white")
name_entry.grid(row=1,column=1,pady=5,sticky="w")

root.mainloop()