import tkinter as tk

root = tk.Tk()
root.geometry("500x300")
root.title("First Name and Last Name")


label1 = tk.Label(root, text="First Name:")
label1.grid(row=0, column=0, padx=10, pady=20)

entry1 = tk.Entry(root)
entry1.grid(row=0, column=1, padx=10, pady=20)


label2 = tk.Label(root, text="Last Name:")
label2.grid(row=1, column=0, padx=10, pady=20)

entry2 = tk.Entry(root)
entry2.grid(row=1, column=1, padx=10, pady=20)


button = tk.Button(root, text="Submit")
button.grid(row=2, column=0, columnspan=2, pady=20)


root.mainloop()