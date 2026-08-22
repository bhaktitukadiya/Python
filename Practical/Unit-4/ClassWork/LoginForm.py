import tkinter as tk

root=tk.Tk()
root.title("Login Form")
root.geometry("450x350")
root.config()
root.resizable(False,False)

card_frame=tk.Frame(root,bd=1,relief="solid",bg="white")
card_frame.pack(fill="both",expand=True)

heading=tk.Label(card_frame,text="Login Form",font=("sagon UI",18,"bold"),bg="white")
heading.pack(pady=(20, 15))

row1=tk.Frame(card_frame,relief="solid",bg="white")
row1.pack(fill="x",padx=25,pady=30)

lbl_user=tk.Label(row1,text="Enter UserName : ",font=("sago ui",15,"italic"),anchor="w",bg="white" )
lbl_user.pack(side="left")

entry_user=tk.Entry(row1,bd=3,font=("sagon UI",10,"bold"))
entry_user.pack(padx="2",side="left",fill="both",expand=True,ipady=5)

row2=tk.Frame(card_frame,relief="groove",bg="white")
row2.pack(fill="x",padx=25,pady=10)

lbl_password=tk.Label(row2,text="Enter Password : ",font=("sago UI",15,"italic"),anchor="w",bg="white")
lbl_password.pack(side="left")

entry_pass=tk.Entry(row2,bd=3,font=("sago UI",10,"bold"))
entry_pass.pack(padx="3",side="left",fill="both",expand=True,ipady=5)

# row3=tk.Frame(card_frame,relief="solid",bg="white")
# row3.pack(fill="x",padx=25,pady=30)

btn=tk.Button(card_frame,text="Submit",font=("sago UI",15),relief="groove",bg="white")
btn.pack(fill="both",padx=55,pady=50)


root.mainloop()