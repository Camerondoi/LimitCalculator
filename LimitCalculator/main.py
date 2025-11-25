import tkinter as tk
import sympy as sp

class LimitCalculator:
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title('Limit Calculator')

        # Configure rows and columns for resizing
        for i in range(5):  # Adjust based on number of rows
            self.root.grid_rowconfigure(i, weight=1)
        for j in range(2):  # We have 2 columns
            self.root.grid_columnconfigure(j, weight=1)

        self.symbol_label = tk.Label(self.root, text='Symbol')
        self.symbol_label.grid(row=0, column=0, padx=5, pady=5, sticky='w')

        self.symbol_text = tk.Entry(self.root)
        self.symbol_text.grid(row=0, column=1, padx=5, pady=5, sticky='ew')

        self.limit_label = tk.Label(self.root, text='Limit')
        self.limit_label.grid(row=1, column=0, padx=5, pady=5, sticky='w')

        self.limit_text = tk.Entry(self.root)
        self.limit_text.grid(row=1, column=1, padx=5, pady=5, sticky='ew')

        self.expression_label = tk.Label(self.root, text='Expression')
        self.expression_label.grid(row=2, column=0, padx=5, pady=5, sticky='w')

        self.expression_text = tk.Entry(self.root)
        self.expression_text.grid(row=2, column=1, padx=5, pady=5, sticky='ew')

        self.calculate_button = tk.Button(self.root, text='Calculate Limit', command=self.calculate_limit)
        self.calculate_button.grid(row=3, column=0, columnspan=2, padx=5, pady=10, sticky='ew')

        self.result_label = tk.Label(self.root, text='-', relief=tk.SUNKEN, anchor='w')
        self.result_label.grid(row=4, column=0, columnspan=2, padx=5, pady=5, sticky='ew')

        self.sym = None
        self.lim = None

        self.root.mainloop()
        
    def calculate_limit(self):
        try:
            self.sym = sp.symbols(self.symbol_text.get())
            expression = self.expression_text.get()
            expression = f'{expression}.doit()' if 'Sum' in expression else expression
            self.lim = sp.limit(expression, self.sym, sp.sympify(self.limit_text.get()))
            self.result_label.config(text=str(self.lim))
        except Exception as e:
            self.result_label.config(text=f"Error: {e}")

# Run the application
LimitCalculator()
