import tkinter as tk
from decimal import Decimal, DecimalException


class Calculator:
    def __init__(self):
        self.clear()

    def clear(self):
        self.display = '0'
        self.first = None
        self.operator = None
        self.new_number = True

    def calculate(self):
        second = Decimal(self.display)
        if self.operator == '+':
            result = self.first + second
        elif self.operator == '−':
            result = self.first - second
        elif self.operator == '×':
            result = self.first * second
        else:
            if second == 0:
                raise ZeroDivisionError
            result = self.first / second
        self.display = format(result.normalize(), 'f') if result else '0'

    def press(self, key):
        if key == 'C':
            self.clear()
            return self.display
        if self.display == 'Error':
            self.clear()
        try:
            if key in '0123456789.':
                if self.new_number:
                    self.display = '0'
                    self.new_number = False
                if key == '.':
                    if '.' not in self.display:
                        self.display += '.'
                elif len(self.display) < 24:
                    self.display = key if self.display == '0' else self.display + key
            elif key in ('+', '−', '×', '÷'):
                if self.operator and not self.new_number:
                    self.calculate()
                self.first = Decimal(self.display)
                self.operator = key
                self.new_number = True
            elif key == '=':
                if self.operator and not self.new_number:
                    self.calculate()
                self.first = None
                self.operator = None
                self.new_number = True
            elif key == '⌫':
                if not self.new_number:
                    self.display = self.display[:-1]
                    if self.display in ('', '-'):
                        self.display = '0'
            elif key == '%':
                self.display = format(Decimal(self.display) / 100, 'f')
                # Treat percentage as a unary operation on the displayed number.
                self.new_number = False
            elif key == '±':
                if self.display != '0':
                    self.display = self.display[1:] if self.display.startswith('-') else '-' + self.display
                self.new_number = False
        except (DecimalException, ZeroDivisionError, ValueError):
            self.clear()
            self.display = 'Error'
        return self.display


def main():
    root = tk.Tk()
    root.title('Calculator')
    root.geometry('320x420')
    root.minsize(280, 350)
    root.configure(bg='#202124')

    calculator = Calculator()
    display = tk.StringVar(value='0')

    expression = tk.StringVar(value='')

    def on_click(key):
        # Capture the pending expression before the equals key clears it.
        previous = ''
        if key == '=' and calculator.operator and not calculator.new_number:
            previous = f'{calculator.first:f} {calculator.operator} {calculator.display} ='

        display.set(calculator.press(key))

        if previous:
            expression.set(previous)
        elif calculator.operator:
            second = '' if calculator.new_number else calculator.display
            expression.set(f'{calculator.first:f} {calculator.operator} {second}'.rstrip())
        else:
            expression.set('')

    expression_label = tk.Label(root, textvariable=expression,
                                anchor='e', font=('Arial', 13),
                                bg='#202124', fg='#bfc3c9')
    expression_label.grid(row=0, column=0, columnspan=4,
                          sticky='ew', padx=12, pady=(10, 0))

    screen = tk.Entry(root, textvariable=display, justify='right',
                      font=('Arial', 24), state='readonly',
                      readonlybackground='#121315', fg='white', bd=0)
    screen.grid(row=1, column=0, columnspan=4, sticky='nsew', padx=12, pady=(2, 12))

    buttons = [
        ['C', '⌫', '%', '÷'],
        ['7', '8', '9', '×'],
        ['4', '5', '6', '−'],
        ['1', '2', '3', '+'],
        ['±', '0', '.', '=']
    ]
    for row, keys in enumerate(buttons, start=2):
        for col, key in enumerate(keys):
            color = '#3578bb' if key == '=' else '#484b50' if key in 'C⌫%÷×−+±' else '#303237'
            button = tk.Button(root, text=key, font=('Arial', 17),
                               bg=color, fg='white', activebackground='#60646a',
                               activeforeground='white', bd=0,
                               command=lambda k=key: on_click(k))
            button.grid(row=row, column=col, sticky='nsew', padx=4, pady=4)

    for col in range(4):
        root.columnconfigure(col, weight=1)
    for row in range(1, 7):
        root.rowconfigure(row, weight=1)
    root.mainloop()


if __name__ == '__main__':
    main()
