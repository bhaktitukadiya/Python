import tkinter as tk

root=tk.Tk()
root.title("Label Frame ")
root.geometry("400x350")
root.resizable(False,False)

lf=tk.LabelFrame(root,text="Gender",bg="lightblue",font=("",15,"bold"))
lf.pack(expand=True,fill="both")
root.mainloop()