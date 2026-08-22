import tkinter as tk

root = tk.Tk()
root.geometry("500x300")
root.title("Label, Entry, and Button Example")

label = tk.Label(root, text="Enter your name:")
label.pack(pady=10)

entry = tk.Entry(root)
entry.pack(pady=10)

button = tk.Button(root, text="Submit")
button.pack(pady=10)

root.mainloop()