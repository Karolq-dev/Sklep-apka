from PyQt6.QtWidgets import QFrame, QVBoxLayout, QLabel, QPushButton


def create_dashboard(stack):
    container = QFrame()
    container.setStyleSheet("background-color: #1e1e1e;")

    layout = QVBoxLayout()

    # 🏷️ tytuł
    title = QLabel("Koszyk")
    title.setStyleSheet("""
        color: white;
        font-size: 20px;
        font-weight: bold;
        padding: 10px;
    """)

    layout.addWidget(title)

    # 🎨 styl kafelka
    def make_tile(text):
        tile = QPushButton(text)

        tile.setStyleSheet("""
            QPushButton {
                background-color: #2c3e50;
                color: white;
                font-size: 16px;
                padding: 20px;
                border-radius: 15px;
                text-align: left;
            }

            QPushButton:hover {
                background-color: #34495e;
            }

            QPushButton:pressed {
                background-color: #1abc9c;
            }
        """)

        tile.setFixedHeight(80)
        return tile

    # KAFEL: KALKULATOR
    calc_tile = make_tile("Kalkulator")
    #przejście do kalkulatora (STACK index 1)
    calc_tile.clicked.connect(lambda: stack.setCurrentIndex(1))
    layout.addWidget(calc_tile)
    
    add_tile = make_tile("Dodaj zakupy")
    add_tile.clicked.connect(lambda: stack.setCurrentIndex(2))
    layout.addWidget(add_tile)



    # pozostałe kafelki
    layout.addWidget(make_tile("Rabaty"))
    layout.addWidget(make_tile("Tygodniowe zakupy"))

    container.setLayout(layout)
    return container