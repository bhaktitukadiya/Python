import tkinter as tk

#Login Form

root = tk.Tk()
root.geometry("500x300")
root.title("Login Form")

label1 = tk.Label(root, text="Username:")
label1.pack(pady=10)

entry1 = tk.Entry(root)
entry1.pack(pady=10)

label2 = tk.Label(root, text="Password:")
label2.pack(pady=10)

entry2 = tk.Entry(root, show="*")
entry2.pack(pady=10)

button = tk.Button(root, text="Login")
button.pack(pady=20)

root.mainloop()