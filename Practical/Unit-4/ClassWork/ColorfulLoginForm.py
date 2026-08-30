import tkinter as tk
from tkinter import ttk


root = tk.Tk()
root.title("NOVA | Sign in")
root.geometry("760x500")
root.minsize(680, 450)
root.configure(bg="#eef2ff")

background = tk.Canvas(root, highlightthickness=0, bg="#eef2ff")
background.pack(fill="both", expand=True)

email_value = tk.StringVar()
password_value = tk.StringVar()
status_value = tk.StringVar(value="")
password_visible = tk.BooleanVar(value=False)


def draw_background(event=None):
	width = background.winfo_width()
	height = background.winfo_height()
	background.delete("all")
	background.create_rectangle(0, 0, width, height, fill="#eef2ff", outline="")
	background.create_oval(width - 210, -120, width + 90, 180, fill="#dbeafe", outline="")
	background.create_oval(-150, height - 170, 160, height + 140, fill="#ede9fe", outline="")
	for offset in range(-height, width, 34):
		background.create_line(offset, 0, offset + height, height, fill="#e0e7ff", width=1)


def toggle_password():
	password_visible.set(not password_visible.get())
	password_entry.configure(show="" if password_visible.get() else "*")
	visibility_button.configure(text="HIDE" if password_visible.get() else "SHOW")


def sign_in():
	if not email_value.get().strip() or not password_value.get():
		status_value.set("Enter your email and password to continue.")
		status_label.configure(foreground="#ff9d9d")
		return
	status_value.set("Access granted. Welcome back to NOVA.")
	status_label.configure(foreground="#8ff0c0")


def focus_next(event):
	password_entry.focus_set()
	return "break"


background.bind("<Configure>", draw_background)

card_shadow = tk.Frame(background, bg="#c7d2fe", width=550, height=370)
card_shadow.place(relx=0.5, rely=0.5, anchor="center", x=10, y=12)
card_shadow.pack_propagate(False)

card = tk.Frame(background, bg="#ffffff", width=550, height=370,
				highlightthickness=1, highlightbackground="#d9def0")
card.place(relx=0.5, rely=0.5, anchor="center")
card.pack_propagate(False)

accent = tk.Frame(card, bg="#7c3aed", width=6)
accent.pack(side="left", fill="y")

content = tk.Frame(card, bg="#ffffff", padx=42, pady=30)
content.pack(fill="both", expand=True)

brand = tk.Label(content, text="N O V A", bg="#ffffff", fg="#7c3aed",
				 font=("Segoe UI", 11, "bold"))
brand.pack(anchor="w")

heading = tk.Label(content, text="Welcome back", bg="#ffffff", fg="#172033",
				   font=("Segoe UI", 27, "bold"))
heading.pack(anchor="w", pady=(8, 2))

subheading = tk.Label(content, text="Sign in to continue your journey.", bg="#ffffff",
					  fg="#64748b", font=("Segoe UI", 10))
subheading.pack(anchor="w", pady=(0, 19))

email_label = tk.Label(content, text="EMAIL ADDRESS", bg="#ffffff", fg="#64748b",
					   font=("Segoe UI", 8, "bold"))
email_label.pack(anchor="w")
email_entry = ttk.Entry(content, textvariable=email_value, font=("Segoe UI", 11))
email_entry.pack(fill="x", ipady=7, pady=(5, 13))

password_label = tk.Label(content, text="PASSWORD", bg="#ffffff", fg="#64748b",
						  font=("Segoe UI", 8, "bold"))
password_label.pack(anchor="w")

password_row = tk.Frame(content, bg="#ffffff")
password_row.pack(fill="x", pady=(5, 9))
password_entry = ttk.Entry(password_row, textvariable=password_value, show="*",
						   font=("Segoe UI", 11))
password_entry.pack(side="left", fill="x", expand=True, ipady=7)
visibility_button = tk.Button(password_row, text="SHOW", command=toggle_password,
							  bg="#ede9fe", fg="#6d28d9", activebackground="#ddd6fe",
							  activeforeground="#4c1d95", relief="flat", bd=0,
							  font=("Segoe UI", 8, "bold"), cursor="hand2", padx=10)
visibility_button.pack(side="right", fill="y", padx=(6, 0))

options = tk.Frame(content, bg="#ffffff")
options.pack(fill="x", pady=(0, 17))
remember = tk.Checkbutton(options, text="Remember me", bg="#ffffff", fg="#64748b",
						  activebackground="#ffffff", activeforeground="#172033",
						  selectcolor="#ede9fe", font=("Segoe UI", 9), cursor="hand2")
remember.pack(side="left")
forgot = tk.Label(options, text="Forgot password?", bg="#ffffff", fg="#6d28d9",
				  font=("Segoe UI", 9, "underline"), cursor="hand2")
forgot.pack(side="right")

sign_in_button = tk.Button(content, text="SIGN IN   ->", command=sign_in, bg="#7c3aed",
						   fg="#ffffff", activebackground="#6d28d9", activeforeground="#ffffff",
						   relief="flat", bd=0, font=("Segoe UI", 10, "bold"),
						   cursor="hand2", pady=11)
sign_in_button.pack(fill="x")

status_label = tk.Label(content, textvariable=status_value, bg="#ffffff",
						fg="#64748b", font=("Segoe UI", 9))
status_label.pack(anchor="w", pady=(11, 0))

email_entry.bind("<Return>", focus_next)
password_entry.bind("<Return>", lambda event: sign_in())
email_entry.focus_set()

style = ttk.Style()
style.theme_use("clam")
style.configure("TEntry", fieldbackground="#f5f7ff", foreground="#172033",
				insertcolor="#7c3aed", borderwidth=0, padding=(10, 5))
style.map("TEntry", fieldbackground=[("focus", "#eef2ff")])

root.mainloop()