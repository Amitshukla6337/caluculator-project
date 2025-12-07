"""
Simple Calculator (Python + Tkinter)
Save as: calculator.py
Run: python3 calculator.py

Features:
- Basic arithmetic: + - * /
- Decimal point
- Parentheses
- Clear (C) and Backspace (⌫)
- Percent (%)
- Scientific functions: sin, cos, tan, sqrt, log, ln, x^y
- Keyboard support for numbers, + - * / . Enter for =, Backspace, C to clear

Note: Uses Python's math module functions. Expression evaluation is done with a restricted eval
using a safe environment that exposes only allowed math functions and constants.
"""

import tkinter as tk
from math import *

# Allowed names for safe eval
_allowed_names = {k: globals().get(k) for k in (
    'sin','cos','tan','asin','acos','atan',
    'sqrt','log','log10','pi','e','pow','fabs','factorial')}
# also expose common names
_allowed_names.update({
    'ln': lambda x: log(x),
    'log': lambda x: log(x),
})

class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Calculator')
        self.resizable(False, False)
        self.expression = ''

        self.create_widgets()
        self.bind_keys()

    def create_widgets(self):
        self.display = tk.Entry(self, font=('Arial', 20), bd=8, relief=tk.RIDGE, justify='right')
        self.display.grid(row=0, column=0, columnspan=5, sticky='nsew', padx=5, pady=5)

        btn_cfg = {'font': ('Arial', 14), 'bd': 4, 'width':5, 'height':2}
        buttons = [
            ('C', 1, 0), ('⌫', 1, 1), ('%', 1, 2), ('/', 1, 3), ('*', 1, 4),
            ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('-', 2, 3), ('(', 2, 4),
            ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('+', 3, 3), (')', 3, 4),
            ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('^', 4, 3), ('sqrt',4,4),
            ('0', 5, 0), ('.', 5, 1), ('=', 5, 2), ('ln',5,3), ('log10',5,4),
            ('sin',6,0), ('cos',6,1), ('tan',6,2), ('fact',6,3), ('pi',6,4)
        ]

        for (text, r, c) in buttons:
            cmd = lambda t=text: self.on_button_click(t)
            b = tk.Button(self, text=text, command=cmd, **btn_cfg)
            b.grid(row=r, column=c, padx=3, pady=3)

    def bind_keys(self):
        for key in '0123456789.+-*/()%':
            self.bind(key, lambda e, k=key: self.on_button_click(k))
        self.bind('<Return>', lambda e: self.on_button_click('='))
        self.bind('<BackSpace>', lambda e: self.on_button_click('⌫'))
        self.bind('<Delete>', lambda e: self.on_button_click('C'))

    def on_button_click(self, char):
        if char == 'C':
            self.expression = ''
            self.update_display()
        elif char == '⌫':
            self.expression = self.expression[:-1]
            self.update_display()
        elif char == '=':
            self.calculate()
        elif char == '%':
            # interpret x% as (x/100)
            self.expression += '/100'
            self.update_display()
        elif char == '^':
            self.expression += '**'
            self.update_display()
        elif char == 'sqrt':
            self.expression += 'sqrt('
            self.update_display()
        elif char == 'ln':
            self.expression += 'ln('
            self.update_display()
        elif char == 'log10':
            self.expression += 'log10('
            self.update_display()
        elif char in ('sin','cos','tan'):
            self.expression += f'{char}('
            self.update_display()
        elif char == 'fact':
            self.expression += 'factorial('
            self.update_display()
        elif char == 'pi':
            self.expression += 'pi'
            self.update_display()
        else:
            self.expression += str(char)
            self.update_display()

    def update_display(self):
        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression)

    def calculate(self):
        expr = self.expression
        try:
            # Safe eval: compile then eval with restricted globals
            code = compile(expr, '<string>', 'eval')
            for name in code.co_names:
                if name not in _allowed_names and name not in ('pow',):
                    raise NameError(f"Use of '{name}' is not allowed")
            result = eval(code, {**_allowed_names}, {})
            self.expression = str(result)
            self.update_display()
        except Exception as e:
            self.expression = ''
            self.update_display()
            self.display.insert(0, 'Error')

if __name__ == '__main__':
    app = Calculator()
    app.mainloop()
