import tkinter as tk
from tkinter import messagebox


def student():
    top = tk.Toplevel(root)
    top.title("Student Form")
    top.geometry("450x350")
    top.resizable(False, False)
    top.configure(bg="#7F1586")

    card_frame = tk.Frame(
        top,
        bg="white",
        bd=1,
        relief="solid"
    )
    card_frame.pack(pady=20)

    lbl = tk.Label(
        card_frame,
        text="Student Form",
        font=("Segoe UI", 22, "bold"),
        fg="#531650",
        bg="white"
    )
    lbl.pack(pady=20)

    entry = tk.Entry(
        card_frame,
        bd=1,
        relief="solid",
        font=("Segoe UI", 11),
        bg="#F8F9FA"
    )
    entry.pack(pady=10)


root = tk.Tk()
root.title("Login Form")
root.geometry("450x350")
root.resizable(False, False)
root.configure(bg="#7F1586")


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
    bg="#531650",
    bd=0,
    relief="solid",
    command=show_message
)
btn_message.pack(pady=20)

root.mainloop()