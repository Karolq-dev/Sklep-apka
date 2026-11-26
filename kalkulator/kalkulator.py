from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QPushButton, QGridLayout
from PyQt6.QtCore import Qt


# LOGIKA KALKULATORA
class CalculatorLogic:
    def __init__(self):
        self.expression = ""
        self.current = ""

    def input_number(self, num):
        self.current += str(num)

    def input_dot(self):
        if "." not in self.current:
            self.current += "."

    def set_operator(self, op):
        # nie dodawaj nic jeśli brak liczby
        if self.current == "":
            return

        self.expression += self.current + op
        self.current = ""

    def calculate(self):
        try:
            self.expression += self.current
            result = eval(self.expression)
            self.expression = ""
            self.current = str(result)
            return self.current
        except:
            self.clear()
            return "Error"

    def backspace(self):
        self.current = self.current[:-1]

    def clear(self):
        self.expression = ""
        self.current = ""

    def percent(self):
        if self.current:
            self.current = str(float(self.current) / 100)


# UI

class CalculatorWindow(QWidget):
    def __init__(self, stack):
        super().__init__()

        self.stack = stack
        self.logic = CalculatorLogic()

        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)

        layout = QVBoxLayout()

  
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        layout.addWidget(self.display)

        self.setLayout(layout)


        grid = QGridLayout()

        buttons = [
            ("7",0,0),("8",0,1),("9",0,2),("/",0,3),
            ("4",1,0),("5",1,1),("6",1,2),("*",1,3),
            ("1",2,0),("2",2,1),("3",2,2),("-",2,3),
            ("0",3,0),(".",3,1),("%",3,2),("+",3,3),
            ("C",4,0),("⌫",4,1),("=",4,2)
        ]

        for t, r, c in buttons:
            btn = QPushButton(t)
            btn.clicked.connect(lambda _, x=t: self.handle(x))
            grid.addWidget(btn, r, c)
            btn.setFixedSize(100, 100)
        layout.addLayout(grid)

        #  powrót
        back = QPushButton("Powrót do menu")
        back.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        layout.addWidget(back)

        self.update_display()


    # MYSZ
  
    def handle(self, t):
        if t.isdigit():
            self.logic.input_number(int(t))

        elif t == ".":
            self.logic.input_dot()

        elif t in "+-*/":
            self.logic.set_operator(t)

        elif t == "=":
            self.display.setText(self.logic.calculate())
            return

        elif t == "C":
            self.logic.clear()

        elif t == "⌫":
            self.logic.backspace()

        elif t == "%":
            self.logic.percent()

        self.update_display()


    #  KLAWIATURA
  
    def keyPressEvent(self, event):
        text = event.text()

        if text.isdigit():
            self.logic.input_number(int(text))

        elif text in "+-*/":
            self.logic.set_operator(text)

        elif text == ".":
            self.logic.input_dot()

        elif event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.display.setText(self.logic.calculate())
            return

        elif event.key() == Qt.Key.Key_Backspace:
            self.logic.backspace()

        elif event.key() == Qt.Key.Key_Delete:
            self.logic.clear()

        self.update_display()


    # WYŚWIETLANIE

    def update_display(self):
        # pokazuj tylko realne dane
        if self.logic.current == "":
            self.display.setText(self.logic.expression)
        else:
            self.display.setText(self.logic.expression + self.logic.current)