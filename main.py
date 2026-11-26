import sys
from PyQt6.QtWidgets import QApplication, QStackedWidget

from tiles.tiles import create_dashboard
from kalkulator.kalkulator import CalculatorWindow
from zrobione_zakupy.zakupydodaj import ZakupyDodajWindow  

app = QApplication(sys.argv)

stack = QStackedWidget()

dashboard = create_dashboard(stack)
calculator = CalculatorWindow(stack)
zakupy_dodaj = ZakupyDodajWindow(stack)

stack.addWidget(dashboard)
stack.addWidget(calculator)
stack.addWidget(zakupy_dodaj)

stack.setCurrentIndex(0)

stack.setWindowTitle("Koszyk")
stack.resize(400, 400)
stack.show()

app.exec()