import tkinter as tk

root=tk.Tk()
root.title("MenuDemo")
root.resizable(False,False)
root.geometry("500x400")

menu_font=("Arial",12,"normal")

menubar=tk.Frame(root, bg="lightgray")
menubar.pack(fill="x")

file_btn=tk.Menubutton(menubar,text="File",font=menu_font,bg="lightgray",padx=15,pady=5)
file_btn.pack(side="left")

filemenu=tk.Menu(file_btn,tearoff=0,font=menu_font)
file_btn["menu"]=filemenu

filemenu.add_command(label="Open")
filemenu.add_command(label="New")
filemenu.add_command(label="Close")
filemenu.add_command(label="Save")
filemenu.add_command(label="Save As")
filemenu.add_separator()
filemenu.add_command(label="Exit")

edit_btn=tk.Menubutton(menubar,text="Edit",
                       font=menu_font,
                       bg="lightgray",
                       padx=15,pady=5)
edit_btn.pack(side="left")

editmenu=tk.Menu(edit_btn,tearoff=0,font=menu_font)
edit_btn["menu"]=editmenu
editmenu.add_command(label="Cut")
editmenu.add_command(label="Copy")
editmenu.add_command(label="Paste")
editmenu.add_separator()
editmenu.add_command(label="Find")
editmenu.add_command(label="Find Next")
editmenu.add_command(label="Replace")

view_btn=tk.Menubutton(menubar,text="View",
                       font=menu_font,
                       bg="lightgray",
                       padx=15,pady=5)
view_btn.pack(side="left")

viewmenu=tk.Menu(view_btn,tearoff=0,font=menu_font)
view_btn["menu"]=viewmenu

viewmenu.add_command(label="Zoom")
viewmenu.add_command(label="Status Bar")
viewmenu.add_command(label="Word Wrap")

root.mainloop()