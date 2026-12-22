import tkinter as tk
from tkinter import messagebox

def show_message():
    username = txt_username.get()
    email = txt_email.get()

    message = "Username: " + username + "\nEmail: " + email
    tk.messagebox.showinfo("User Information", message)

try:
    window = tk.Tk()
    window.title("User Form")
    window.geometry("400x300")

    # Username
    label1 = tk.Label(window, text="Username")
    label1.pack()

    txt_username = tk.Entry(window)
    txt_username.pack()

    # Email
    label2 = tk.Label(window, text="Email")
    label2.pack()

    txt_email = tk.Entry(window)
    txt_email.pack()

    # Password
    label3 = tk.Label(window, text="Password")
    label3.pack()

    txt_password = tk.Entry(window, show="*")
    txt_password.pack()

    # Button
    button = tk.Button(
        window,
        text="Submit",
        command=show_message
    )
    button.pack(pady=20)

    window.mainloop()
except Exception as e:
    print("An error occurred:", e)
