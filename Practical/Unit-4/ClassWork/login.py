import tkinter as tk

root = tk.Tk()
root.title("Login Form")
root.geometry("450x350")
root.resizable(False, False)
root.configure(bg="#7F1586")

# Card Frame
card_frame = tk.Frame(
    root,
    bg="white",
    bd=1,
    relief="solid"
)
card_frame.pack(fill="both", expand=True, padx=20, pady=20)

# Heading
heading = tk.Label(
    card_frame,
    text="Login Form",
    font=("Segoe UI", 22, "bold"),
    fg="#531650",
    bg="white"
)
heading.pack(pady=(20, 5))

# Username Row
row1 = tk.Frame(card_frame, bg="white")
row1.pack(fill="x", padx=35, pady=8)

lbl_user = tk.Label(
    row1,
    text="Username",
    font=("Segoe UI", 11, "bold"),
    fg="#333333",
    bg="white",
    width=12,
    anchor="w"
)
lbl_user.pack(side="left")

entry_user = tk.Entry(
    row1,
    bd=1,
    relief="solid",
    font=("Segoe UI", 11),
    bg="#F8F9FA"
)
entry_user.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=6
)

# Password Row
row2 = tk.Frame(card_frame, bg="white")
row2.pack(fill="x", padx=35, pady=8)

lbl_password = tk.Label(
    row2,
    text="Password",
    font=("Segoe UI", 11, "bold"),
    fg="#333333",
    bg="white",
    width=12,anchor="w"
)

lbl_password.pack(side="left")

entry_pass = tk.Entry(
    row2,
    bd=1,
    relief="solid",
    font=("Segoe UI", 11),
    bg="#F8F9FA",
    show="*"
)
entry_pass.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=6
)

row4 = tk.Frame(card_frame, bg="white")
row4.pack(fill="x", padx=35, pady=(0, 10))

cbk=tk.Checkbutton(
    row4,
    text="Show Password",
    font=("Segoe UI", 9),
    fg="#333333",
    bg="white",
    activebackground="white",
    activeforeground="#333333",
    cursor="hand2"
)
cbk.pack(side="left", padx=(10, 0))

# Login Button
row3 = tk.Frame(card_frame, bg="white")
row3.pack(fill="x", padx=35, pady=(20, 10))

btn = tk.Button(
    row3,
    text="LOGIN",
    font=("Segoe UI", 11, "bold"),
    fg="white",
    bg="#7F1586",
    activebackground="#460C43",
    # activeforeground="white",
    relief="flat",
    cursor="hand2",
    bd=3
)
btn.pack(fill="x", ipady=8)

root.mainloop()