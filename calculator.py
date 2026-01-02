import tkinter as tk
from tkinter import messagebox

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Calculator")
        self.root.geometry("300x400")
        self.root.resizable(False, False)

        self.expression = ""
        self.input_text = tk.StringVar()

        # Create display
        self.display = tk.Entry(root, textvariable=self.input_text, font=('Arial', 20), bd=10, insertwidth=4, width=14, borderwidth=4)
        self.display.grid(row=0, column=0, columnspan=4)

        # Create buttons
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '.', '=', '+',
            'C'
        ]

        row_val = 1
        col_val = 0

        for button in buttons:
            if button == '=':
                tk.Button(root, text=button, padx=20, pady=20, font=('Arial', 18), command=self.calculate).grid(row=row_val, column=col_val, columnspan=2, sticky="nsew")
                col_val += 2
            elif button == 'C':
                tk.Button(root, text=button, padx=20, pady=20, font=('Arial', 18), command=self.clear).grid(row=row_val, column=col_val, columnspan=2, sticky="nsew")
                col_val += 2
            else:
                tk.Button(root, text=button, padx=20, pady=20, font=('Arial', 18), command=lambda b=button: self.append_to_expression(b)).grid(row=row_val, column=col_val, sticky="nsew")
                col_val += 1

            if col_val > 3:
                col_val = 0
                row_val += 1

        # Configure grid weights for resizing
        for i in range(5):
            root.grid_rowconfigure(i, weight=1)
        for i in range(4):
            root.grid_columnconfigure(i, weight=1)

    def append_to_expression(self, value):
        self.expression += str(value)
        self.input_text.set(self.expression)

    def calculate(self):
        try:
            result = str(eval(self.expression))
            self.input_text.set(result)
            self.expression = result
        except ZeroDivisionError:
            messagebox.showerror("Error", "Cannot divide by zero")
            self.clear()
        except Exception as e:
            messagebox.showerror("Error", "Invalid input")
            self.clear()

    def clear(self):
        self.expression = ""
        self.input_text.set("")

if __name__ == "__main__":
    root = tk.Tk()
    calc = Calculator(root)
    root.mainloop()
