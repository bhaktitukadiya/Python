from tkinter import *
from tokenize import String

root=Tk()
root.title("Radio Button")
root.geometry("400x300")
root.resizable(False,False)
root.configure(bg="#CBD4DD")

gen=StringVar()
gen.set("Female")

def check_gen():
    print(gen.get())

rb1=Radiobutton(root,text="Male",
                value="Male",
                variable=gen,
                command=check_gen
                ).pack(
                    pady=10,
                    anchor="w"
                    )
rb2=Radiobutton(root,text="Female",
                value="Female",
                variable=gen,
                command=check_gen
                ).pack(
                    pady=10,
                    anchor="w")
rb3=Radiobutton(root,text="Other",
                value="Other",
                variable=gen,
                command=check_gen
                ).pack(
                    pady=10,
                    anchor="w")

lbl=Label(root,textvariable=gen
          ).pack(pady=10)
root.mainloop()