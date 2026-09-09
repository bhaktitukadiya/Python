import tkinter as tk
from tkinter import messagebox


def student():
    top = tk.Toplevel(root)
    top.title("Student Form")
    top.geometry("750x650")
    top.resizable(False, False)
    top.configure(bg="#CBD4DD")

    lbl = tk.Label(
        top,
        text="Student Registration Form",
        font=("Segoe UI", 22, "bold"),
        fg="white",
        bg="#042648"
    )
    lbl.pack(pady=5,fill="x")

    card_frame = tk.Frame(
        top,
        bg="white",
        bd=1,
        relief="solid"
    )
    card_frame.pack(pady=10, padx=10, fill="both", expand=True)

    card_frame.grid_columnconfigure(0, weight=2)
    card_frame.grid_columnconfigure(1, weight=2)

    name= tk.Label(
        card_frame,
        text="Enter Name:",
        font=("Segoe UI", 11),
        fg="#042648",
        bg="white"
    )
    name.grid(row=0, column=0, padx=10, pady=10,sticky="e")

    name_entry = tk.Entry(
        card_frame,
        bd=1,
        relief="solid",
        font=("Segoe UI", 11),
        bg="#F8F9FA"
    )
    name_entry.grid(row=0, column=1, padx=10, pady=10,sticky="w")

    # Email FIeld 

    Email= tk.Label(
        card_frame,
        text="Enter Email : ",
        font=("Segoe UI", 11),
        fg="#042648",
        bg="white"
    )
    Email.grid(row=1, column=0, padx=10, pady=10,sticky="e")

    email_entry = tk.Entry(
        card_frame,
        bd=1,
        relief="solid",
        font=("Segoe UI", 11),
        bg="#F8F9FA"
    )
    email_entry.grid(row=1, column=1, padx=10, pady=10,sticky="w")

    #Mobile Number Field 

    Mobile= tk.Label(
        card_frame,
        text="Enter Mobile Number:",
        font=("Segoe UI", 11),
        fg="#042648",
        bg="white"
    )
    Mobile.grid(row=2, column=0, padx=10, pady=10,sticky="e")

    mobile_entry = tk.Entry(
        card_frame,
        bd=1,
        relief="solid",
        font=("Segoe UI", 11),
        bg="#F8F9FA"
    )
    mobile_entry.grid(row=2, column=1, padx=10, pady=10,sticky="w")

    save_btn=tk.Button(card_frame,text="Save",
                       font=("Arial",15,"bold"),
                       fg="white",
                       bg="#042648",
                       activebackground="black",
                       activeforeground="white"
                       )
    save_btn.grid(row=3,column=0,columnspan=2,padx=10,pady=10,sticky="ew")
    cancel_btn=tk.Button(card_frame,text="Cancel",
                         font=("Arial",15,"bold"),
                         fg="white",
                         bg="#042648")
    cancel_btn.grid(row=4,column=0,columnspan=2,padx=10,pady=2,sticky="ew")

root = tk.Tk()
root.title("Login Form")
root.geometry("450x350")
root.resizable(False, False)
root.configure(bg="lightpink")


def show_message():
    result = messagebox.askyesno(
        "Confirmation",
        "Do you want to open the Student Form?"
    )

    if result:
        student()


btn_message = tk.Button(
    root,
    text="Show Message",
    font=("Segoe UI", 11, "bold"),
    fg="#FFFFFF",
    bg="#150B35",
    bd=2,
    relief="groove",
    command=show_message
)
btn_message.pack(pady=20)

root.mainloop()