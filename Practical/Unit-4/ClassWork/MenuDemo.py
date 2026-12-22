import tkinter as tk

root=tk.Tk()
root.title("MenuDemo")
root.resizable(False,False)
root.geometry("500x400")

menu_font = ("Arial", 12, "normal")

menubar=tk.Menu(root,font=menu_font)

filemenu=tk.Menu(menubar,tearoff=0,font=menu_font)
menubar.add_cascade(label="File",menu=filemenu)

filemenu.add_command(label="Open")
filemenu.add_command(label="New")
filemenu.add_command(label="Close")
filemenu.add_command(label="Save")
filemenu.add_command(label="Save As")

sub_save=tk.Menu(filemenu,tearoff=0,font=menu_font)
filemenu.add_cascade(label="Save As",menu=sub_save)
sub_save.add_command(label="PDF")
sub_save.add_command(label="Word")
sub_save.add_command(label="Excel")

filemenu.add_separator()
filemenu.add_command(label="Exit")

editmenu=tk.Menu(menubar,tearoff=0,font=menu_font)
menubar.add_cascade(label="edit",menu=editmenu)
editmenu.add_command(label="Cut")
editmenu.add_command(label="Copy")
editmenu.add_command(label="Paste")

editmenu.add_separator()

editmenu.add_command(label="Find")
editmenu.add_command(label="Find Next")
editmenu.add_command(label="Replace")

viewmenu=tk.Menu(menubar,tearoff=0,font=menu_font)
menubar.add_cascade(label="View",menu=viewmenu)

viewmenu.add_command(label="Zoom")
viewmenu.add_command(label="Status Bar")
viewmenu.add_command(label="Word Wrap")

root.config(menu=menubar)
root.mainloop()