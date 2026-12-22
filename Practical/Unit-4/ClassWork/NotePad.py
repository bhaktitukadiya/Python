import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog, font


# -----------------------------
# Main Window
# -----------------------------
root = tk.Tk()

root.title("Untitled - Notepad")
root.geometry("900x600")
root.minsize(600, 400)


# -----------------------------
# Variables
# -----------------------------
current_file = None
word_wrap = True
dark_mode = False

# -----------------------------
# Fonts
# -----------------------------
text_font = font.Font(
    family="Consolas",
    size=14
)

menu_font = ("Arial", 11, "bold")


# -----------------------------
# Theme Colors
# -----------------------------
LIGHT_BG = "white"
LIGHT_FG = "black"

DARK_BG = "#1e1e1e"
DARK_FG = "#ffffff"

LIGHT_MENU = "#f0f0f0"
DARK_MENU = "#252526"


# -----------------------------
# Text Area
# -----------------------------
text_area = tk.Text(
    root,
    font=text_font,
    bg=LIGHT_BG,
    fg=LIGHT_FG,
    insertbackground=LIGHT_FG,
    undo=True,
    wrap="word"
)

text_area.pack(
    fill="both",
    expand=True
)


# -----------------------------
# Status Bar
# -----------------------------
status_bar = tk.Label(
    root,
    text="Ln 1, Col 1",
    anchor="w",
    padx=10
)

status_bar.pack(
    side="bottom",
    fill="x"
)


# =========================================================
# FUNCTIONS
# =========================================================

# -----------------------------
# Update Status Bar
# -----------------------------
def update_status(event=None):

    position = text_area.index(tk.INSERT)

    line, column = position.split(".")

    status_bar.config(
        text=f"Ln {line}, Col {int(column) + 1}"
    )


# -----------------------------
# New File
# -----------------------------
def new_file():

    global current_file

    if text_area.edit_modified():

        answer = messagebox.askyesnocancel(
            "Notepad",
            "Do you want to save changes?"
        )

        if answer is None:
            return

        if answer:
            save_file()

    text_area.delete("1.0", tk.END)

    current_file = None

    root.title("Untitled - Notepad")

    text_area.edit_modified(False)


# -----------------------------
# Open File
# -----------------------------
def open_file():

    global current_file

    file = filedialog.askopenfilename(
        filetypes=[
            ("Text Files", "*.txt"),
            ("Python Files", "*.py"),
            ("All Files", "*.*")
        ]
    )

    if file:

        try:

            with open(
                file,
                "r",
                encoding="utf-8"
            ) as f:

                content = f.read()

            text_area.delete(
                "1.0",
                tk.END
            )

            text_area.insert(
                "1.0",
                content
            )

            current_file = file

            root.title(
                file.split("/")[-1] +
                " - Notepad"
            )

            text_area.edit_modified(False)

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )


# -----------------------------
# Save File
# -----------------------------
def save_file():

    global current_file

    if current_file is None:

        save_as_file()

    else:

        try:

            with open(
                current_file,
                "w",
                encoding="utf-8"
            ) as f:

                f.write(
                    text_area.get(
                        "1.0",
                        tk.END
                    )
                )

            text_area.edit_modified(False)

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )


# -----------------------------
# Save As
# -----------------------------
def save_as_file():

    global current_file

    file = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[
            ("Text Files", "*.txt"),
            ("Python Files", "*.py"),
            ("All Files", "*.*")
        ]
    )

    if file:

        try:

            with open(
                file,
                "w",
                encoding="utf-8"
            ) as f:

                f.write(
                    text_area.get(
                        "1.0",
                        tk.END
                    )
                )

            current_file = file

            root.title(
                file.split("/")[-1] +
                " - Notepad"
            )

            text_area.edit_modified(False)

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )


# -----------------------------
# Close
# -----------------------------
def close_file():

    global current_file

    text_area.delete(
        "1.0",
        tk.END
    )

    current_file = None

    root.title(
        "Untitled - Notepad"
    )

    text_area.edit_modified(False)


# -----------------------------
# Exit
# -----------------------------
def exit_app():

    if text_area.edit_modified():

        answer = messagebox.askyesnocancel(
            "Notepad",
            "Do you want to save changes?"
        )

        if answer is None:
            return

        if answer:
            save_file()

    root.destroy()


# =========================================================
# EDIT FUNCTIONS
# =========================================================

def cut_text():

    text_area.event_generate(
        "<<Cut>>"
    )


def copy_text():

    text_area.event_generate(
        "<<Copy>>"
    )


def paste_text():

    text_area.event_generate(
        "<<Paste>>"
    )


def select_all():

    text_area.tag_add(
        "sel",
        "1.0",
        "end"
    )


def undo():

    try:
        text_area.edit_undo()
    except:
        pass


def redo():

    try:
        text_area.edit_redo()
    except:
        pass


# =========================================================
# FIND
# =========================================================

def find_text():

    word = simpledialog.askstring(
        "Find",
        "Enter text to find:"
    )

    if word:

        start = "1.0"

        while True:

            position = text_area.search(
                word,
                start,
                stopindex=tk.END
            )

            if not position:
                break

            end = f"{position}+{len(word)}c"

            text_area.tag_add(
                "find",
                position,
                end
            )

            start = end

        text_area.tag_config(
            "find",
            background="yellow",
            foreground="black"
        )


# =========================================================
# REPLACE
# =========================================================

def replace_text():

    find_word = simpledialog.askstring(
        "Replace",
        "Find:"
    )

    if not find_word:
        return

    replace_word = simpledialog.askstring(
        "Replace",
        "Replace with:"
    )

    if replace_word is None:
        return

    content = text_area.get(
        "1.0",
        tk.END
    )

    content = content.replace(
        find_word,
        replace_word
    )

    text_area.delete(
        "1.0",
        tk.END
    )

    text_area.insert(
        "1.0",
        content
    )


# =========================================================
# FONT SIZE
# =========================================================

def increase_font():

    size = text_font.cget("size")

    text_font.configure(
        size=size + 2
    )


def decrease_font():

    size = text_font.cget("size")

    if size > 6:

        text_font.configure(
            size=size - 2
        )


def reset_font():

    text_font.configure(
        family="Consolas",
        size=14,
        weight="normal"
    )


# =========================================================
# WORD WRAP
# =========================================================

def toggle_word_wrap():

    global word_wrap

    if word_wrap:

        text_area.config(
            wrap="none"
        )

        word_wrap = False

    else:

        text_area.config(
            wrap="word"
        )

        word_wrap = True


# =========================================================
# DAY / NIGHT THEME
# =========================================================

def toggle_theme():

    global dark_mode

    if dark_mode:

        # DAY MODE
        text_area.config(
            bg=LIGHT_BG,
            fg=LIGHT_FG,
            insertbackground=LIGHT_FG
        )

        root.config(
            bg=LIGHT_MENU
        )

        menubar.config(
            bg=LIGHT_MENU,
            fg=LIGHT_FG
        )

        status_bar.config(
            bg=LIGHT_MENU,
            fg=LIGHT_FG
        )

        for menu in [
            filemenu,
            editmenu,
            viewmenu,
            formatmenu,
            thememenu
        ]:

            menu.config(
                bg=LIGHT_MENU,
                fg=LIGHT_FG,
                activebackground="#0078D7",
                activeforeground="white"
            )

        dark_mode = False

    else:

        # NIGHT MODE
        text_area.config(
            bg=DARK_BG,
            fg=DARK_FG,
            insertbackground=DARK_FG
        )

        root.config(
            bg=DARK_MENU
        )

        menubar.config(
            bg=DARK_MENU,
            fg=DARK_FG
        )

        status_bar.config(
            bg=DARK_MENU,
            fg=DARK_FG
        )

        for menu in [
            filemenu,
            editmenu,
            viewmenu,
            formatmenu,
            thememenu
        ]:

            menu.config(
                bg=DARK_MENU,
                fg=DARK_FG,
                activebackground="#0078D7",
                activeforeground="white"
            )

        dark_mode = True


# =========================================================
# MENU BAR
# =========================================================

menubar = tk.Menu(
    root,
    font=menu_font
)


# -----------------------------
# FILE MENU
# -----------------------------

filemenu = tk.Menu(
    menubar,
    tearoff=0,
    font=menu_font
)

menubar.add_cascade(
    label="File",
    menu=filemenu
)

filemenu.add_command(
    label="New",
    command=new_file,
    accelerator="Ctrl+N"
)

filemenu.add_command(
    label="Open",
    command=open_file,
    accelerator="Ctrl+O"
)

filemenu.add_command(
    label="Save",
    command=save_file,
    accelerator="Ctrl+S"
)

filemenu.add_command(
    label="Save As",
    command=save_as_file
)

filemenu.add_separator()

filemenu.add_command(
    label="Close",
    command=close_file
)

filemenu.add_separator()

filemenu.add_command(
    label="Exit",
    command=exit_app
)


# -----------------------------
# EDIT MENU
# -----------------------------

editmenu = tk.Menu(
    menubar,
    tearoff=0,
    font=menu_font
)

menubar.add_cascade(
    label="Edit",
    menu=editmenu
)

editmenu.add_command(
    label="Undo",
    command=undo,
    accelerator="Ctrl+Z"
)

editmenu.add_command(
    label="Redo",
    command=redo,
    accelerator="Ctrl+Y"
)

editmenu.add_separator()

editmenu.add_command(
    label="Cut",
    command=cut_text,
    accelerator="Ctrl+X"
)

editmenu.add_command(
    label="Copy",
    command=copy_text,
    accelerator="Ctrl+C"
)

editmenu.add_command(
    label="Paste",
    command=paste_text,
    accelerator="Ctrl+V"
)

editmenu.add_command(
    label="Select All",
    command=select_all,
    accelerator="Ctrl+A"
)

editmenu.add_separator()

editmenu.add_command(
    label="Find",
    command=find_text,
    accelerator="Ctrl+F"
)

editmenu.add_command(
    label="Replace",
    command=replace_text,
    accelerator="Ctrl+H"
)


# -----------------------------
# VIEW MENU
# -----------------------------

viewmenu = tk.Menu(
    menubar,
    tearoff=0,
    font=menu_font
)

menubar.add_cascade(
    label="View",
    menu=viewmenu
)

viewmenu.add_command(
    label="Word Wrap",
    command=toggle_word_wrap
)

viewmenu.add_command(
    label="Status Bar"
)


# -----------------------------
# FORMAT MENU
# -----------------------------

formatmenu = tk.Menu(
    menubar,
    tearoff=0,
    font=menu_font
)

menubar.add_cascade(
    label="Format",
    menu=formatmenu
)

formatmenu.add_command(
    label="Increase Font",
    command=increase_font
)

formatmenu.add_command(
    label="Decrease Font",
    command=decrease_font
)

formatmenu.add_command(
    label="Reset Font",
    command=reset_font
)


# -----------------------------
# THEME MENU
# -----------------------------

thememenu = tk.Menu(
    menubar,
    tearoff=0,
    font=menu_font
)

menubar.add_cascade(
    label="Theme",
    menu=thememenu
)

thememenu.add_command(
    label="Day Theme",
    command=lambda: set_day()
)

thememenu.add_command(
    label="Night Theme",
    command=lambda: set_night()
)


# -----------------------------
# Theme Functions
# -----------------------------

def set_day():

    global dark_mode

    dark_mode = True
    toggle_theme()


def set_night():

    global dark_mode

    dark_mode = False
    toggle_theme()


# Add menu bar
root.config(
    menu=menubar
)


# =========================================================
# KEYBOARD SHORTCUTS
# =========================================================

root.bind(
    "<Control-n>",
    lambda event: new_file()
)

root.bind(
    "<Control-o>",
    lambda event: open_file()
)

root.bind(
    "<Control-s>",
    lambda event: save_file()
)

root.bind(
    "<Control-f>",
    lambda event: find_text()
)

root.bind(
    "<Control-h>",
    lambda event: replace_text()
)

root.bind(
    "<Control-a>",
    lambda event: select_all()
)

root.bind(
    "<Control-z>",
    lambda event: undo()
)

root.bind(
    "<Control-y>",
    lambda event: redo()
)

root.bind(
    "<KeyRelease>",
    update_status
)


# Window close button
root.protocol(
    "WM_DELETE_WINDOW",
    exit_app
)


# Start
root.mainloop()