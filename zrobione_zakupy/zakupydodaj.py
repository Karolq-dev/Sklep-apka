from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLineEdit,
    QPushButton,
    QLabel,
    QMessageBox,
    QComboBox,
    QDateEdit
)
from PyQt6.QtCore import QDate

from db import get_connection


class ZakupyDodajWindow(QWidget):

    def __init__(self, stack):
        super().__init__()

        self.stack = stack

        layout = QVBoxLayout()

        # ===== TYTUŁ =====
        title = QLabel("Dodaj zakup")

        # ===== NAZWA =====
        self.nazwa_input = QLineEdit()
        self.nazwa_input.setPlaceholderText("Nazwa produktu")

        # ===== KATEGORIA =====
        self.kategoria_input = QComboBox()
        self.kategoria_input.addItems([
            "Spożywcze",
            "Chemia",
            "Elektronika",
            "Ubrania",
            "Inne"
        ])

        # ===== CENA =====
        self.cena_input = QLineEdit()
        self.cena_input.setPlaceholderText("Cena (np. 19.99)")

        # ===== RABAT =====
        self.rabat_input = QLineEdit()
        self.rabat_input.setPlaceholderText("Rabat % (np. 10)")

        # ===== DATA =====
        self.data_input = QDateEdit()
        self.data_input.setCalendarPopup(True)
        self.data_input.setDate(QDate.currentDate())

        # ===== PRZYCISK DODAJ =====
        self.button = QPushButton("Dodaj zakup")
        self.button.clicked.connect(self.save_to_db)

        # ===== POWRÓT =====
        back = QPushButton("Powrót do menu")
        back.clicked.connect(lambda: self.stack.setCurrentIndex(0))

        # ===== LAYOUT =====
        layout.addWidget(title)

        layout.addWidget(QLabel("Nazwa"))
        layout.addWidget(self.nazwa_input)

        layout.addWidget(QLabel("Kategoria"))
        layout.addWidget(self.kategoria_input)

        layout.addWidget(QLabel("Cena"))
        layout.addWidget(self.cena_input)

        layout.addWidget(QLabel("Rabat (%)"))
        layout.addWidget(self.rabat_input)

        layout.addWidget(QLabel("Data zakupu"))
        layout.addWidget(self.data_input)

        layout.addWidget(self.button)
        layout.addWidget(back)

        self.setLayout(layout)

    # =========================
    # ZAPIS DO BAZY
    # =========================
    def save_to_db(self):

        nazwa = self.nazwa_input.text().strip()
        kategoria = self.kategoria_input.currentText()
        data = self.data_input.date().toString("yyyy-MM-dd")

        # ===== WALIDACJA NAZWY =====
        if not nazwa:
            QMessageBox.warning(self, "Błąd", "Podaj nazwę produktu")
            return

        # ===== CENA =====
        try:
            cena = float(self.cena_input.text())
        except:
            QMessageBox.warning(self, "Błąd", "Cena musi być liczbą")
            return

        # ===== RABAT =====
        try:
            rabat_text = self.rabat_input.text().strip()
            rabat = float(rabat_text) if rabat_text else 0.0

            if rabat < 0 or rabat > 100:
                raise ValueError()

        except:
            QMessageBox.warning(self, "Błąd", "Rabat musi być 0–100")
            return

        cena_po_rabacie = cena - (cena * rabat / 100)

        # ===== BAZA DANYCH =====
        try:
            conn = get_connection()
            cur = conn.cursor()

            cur.execute("""
                INSERT INTO zakupy
                (nazwa, kategoria, cena, rabat, data_zakupu)
                VALUES (%s, %s, %s, %s, %s)
            """, (nazwa, kategoria, cena_po_rabacie, rabat, data))

            conn.commit()
            cur.close()
            conn.close()

            QMessageBox.information(
                self,
                "Sukces",
                f"Dodano zakup!\nCena po rabacie: {cena_po_rabacie:.2f} zł"
            )

            # RESET
            self.nazwa_input.clear()
            self.cena_input.clear()
            self.rabat_input.clear()

        except Exception as e:
            QMessageBox.critical(self, "Błąd bazy danych", str(e))