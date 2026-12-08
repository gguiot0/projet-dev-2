import tkinter as tk
from tkinter import ttk, Frame, Button

class Table(ttk.Treeview):
    def __init__(self, parent, data: list[tuple], columns: list[str], orient = 'vertical', style: str=''):
        self.root = parent
        super().__init__(self.root, columns=columns, show='headings', style=style)
        self.columns = columns
        self.data = data
        for i in self.columns:
            self.heading(i, text=i)
            self.column(i, anchor=tk.CENTER)

        for item in self.data:
            self.insert('', tk.END, values=item)

        # Add scrollbar
        ori = tk.VERTICAL if orient=='vertical' else tk.HORIZONTAL if orient=='horizontal' else 0
        if not ori: raise ValueError
        self.scrollbar = ttk.Scrollbar(self.root, orient=ori, command=self.yview)
        self.configure(yscrollcommand=self.scrollbar.set)

        self.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

def tableau(root: tk.Tk, row: int, column:int, data: list[tuple[any]], columns: list[str], new_title: str|None=None, centered: bool = True):
    """cree un tableau dans une nouvelle frame de root et peut changer le titre de la fenetre. Renvoie le tableau cree"""
    style = ttk.Style()
    style.configure('Custom.Treeview', font=('Arial', 12))
    # Configure the font for the headings separately
    style.configure('Custom.Treeview.Heading', font=('Arial', 12, 'bold'))
    if new_title:
        root.title(new_title)
    tab = Frame(root)
    tab.grid(row=row, column=column, sticky='nsew')
    if centered: root.grid_columnconfigure(column, weight=1)
    if centered: root.grid_rowconfigure(row, weight=1)
    return Table(tab, data, columns, style='Custom.Treeview')

def boutton(root: tk.Tk, text: str, funct, row: int, col: int, centered: bool = True, columnspan = 1):
    """cree un boutton dans une nouvelle frame de root"""
    but = Frame(root)
    if centered:
        but.grid(row=row, column=col, columnspan=columnspan, sticky='nsew')
        but.columnconfigure(0, weight=1)
    ttk.Style().configure('TButton', font=('Helvetica', 12))
    b = ttk.Button(but, text=text, command=funct)
    b.grid(row=0, column=0, padx=10)
    return b

def add_placeholder(entry: tk.Entry, placeholder_text: str, func_on_return):
    def on_focus_in(event):
        if entry.get() == placeholder_text:
            entry.delete(0, tk.END)
            entry.config(fg="black")

    def on_focus_out(event):
        if not entry.get():
            entry.insert(0, placeholder_text)
            entry.config(fg="grey")

    entry.insert(0, placeholder_text)
    entry.config(fg="grey")
    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)
    entry.bind('<Return>', func_on_return)

def entry(frame, placeholder, row, column, func_on_return=''):
    e = tk.Entry(frame)
    add_placeholder(e, placeholder, func_on_return)
    e.grid(row=row, column=column)
    return e