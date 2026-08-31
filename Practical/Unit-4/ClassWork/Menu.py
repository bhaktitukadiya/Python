import tkinter as tk

root=tk.Tk()
root.title("MenuBar")
root.geometry("400x300")
root.resizable(False,False)
root.configure(bg="#38063B")

cframe=tk.Frame(
    root,
    bg="white",
    bd=1,
    relief="solid"
)
cframe.pack(fill=tk.BOTH, expand=True)
menubarr=tk.Menu(cframe)

file_menu=tk.Menu(menubarr)

new=file_menu.add_command(label="New")
open=file_menu.add_command(label="Open")
close=file_menu.add_command(label="Close")

menubarr.add_cascade(label="File", menu=file_menu)
root.config(menu=menubarr)
root.mainloop()