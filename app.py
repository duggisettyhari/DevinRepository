"""Tkinter GUI for the calculator app.

Run with: python3 app.py
Requires the python3-tk system package on Debian/Ubuntu.
"""

import tkinter as tk

from calculator import evaluate

BUTTONS = [
    ("C", 1, 0), ("(", 1, 1), (")", 1, 2), ("/", 1, 3),
    ("7", 2, 0), ("8", 2, 1), ("9", 2, 2), ("*", 2, 3),
    ("4", 3, 0), ("5", 3, 1), ("6", 3, 2), ("-", 3, 3),
    ("1", 4, 0), ("2", 4, 1), ("3", 4, 2), ("+", 4, 3),
    ("0", 5, 0), (".", 5, 1), ("%", 5, 2), ("=", 5, 3),
]


class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.expression = ""
        self.display_var = tk.StringVar(value="0")

        root.title("Calculator")
        root.resizable(False, False)

        display = tk.Entry(
            root,
            textvariable=self.display_var,
            font=("Arial", 24),
            justify="right",
            state="readonly",
            readonlybackground="white",
            bd=8,
            relief=tk.FLAT,
        )
        display.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=6, pady=6, ipady=8)

        for label, row, col in BUTTONS:
            tk.Button(
                root,
                text=label,
                font=("Arial", 18),
                width=4,
                height=2,
                command=lambda value=label: self.on_press(value),
            ).grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

        for col in range(4):
            root.columnconfigure(col, weight=1)

        root.bind("<Key>", self.on_key)
        root.bind("<Return>", lambda _event: self.on_press("="))
        root.bind("<BackSpace>", lambda _event: self.on_backspace())
        root.bind("<Escape>", lambda _event: self.on_press("C"))

    def on_press(self, value):
        if value == "C":
            self.expression = ""
            self.display_var.set("0")
        elif value == "=":
            self.on_equals()
        else:
            self.expression += value
            self.display_var.set(self.expression)

    def on_equals(self):
        if not self.expression:
            return
        try:
            result = evaluate(self.expression)
        except (ValueError, ZeroDivisionError):
            self.expression = ""
            self.display_var.set("Error")
            return
        self.expression = str(result)
        self.display_var.set(self.expression)

    def on_backspace(self):
        self.expression = self.expression[:-1]
        self.display_var.set(self.expression or "0")

    def on_key(self, event):
        if event.char in "0123456789+-*/%().":
            self.on_press(event.char)


def main():
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
