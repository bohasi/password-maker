import sys
import random
import string
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QLabel, QRadioButton, QButtonGroup,
    QTextEdit, QPushButton, QMessageBox
)
from PyQt5.QtGui import QIcon, QFont, QPalette, QColor
from PyQt5.QtCore import Qt
class Windo(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowIcon(QIcon("Password Generator Icon Design"))
        self.setFixedSize(700, 500)
        self.setWindowTitle("Password Maker")
        palette = QPalette()
        palette.setColor(QPalette.Window, QColor("#EAF2F8"))
        self.setPalette(palette)
        self.label1 = QLabel("Welcome to Password Maker!", self)
        self.label1.setGeometry(10, 18, 680, 60)
        self.label1.setFont(QFont("Arial", 22, QFont.Bold))
        self.label1.setAlignment(Qt.AlignCenter)
        self.label1.setStyleSheet("color: #1A5276;")
        self.label2 = QLabel("Please select the password strength:", self)
        self.label2.setGeometry(20, 95, 460, 40)
        self.label2.setFont(QFont("Arial", 14))
        self.label2.setStyleSheet("color: #2E4053;")
        self.label2.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        self.but1 = QRadioButton("Low", self)
        self.but2 = QRadioButton("Medium", self)
        self.but3 = QRadioButton("High", self)
        self.Group1 = QButtonGroup(self)
        self.Group1.addButton(self.but1)
        self.Group1.addButton(self.but2)
        self.Group1.addButton(self.but3)
        x_left = 40
        y_start = 150
        spacing = 45
        for i, btn in enumerate([self.but1, self.but2, self.but3]):
            btn.setGeometry(x_left, y_start + i * spacing, 200, 36)
            btn.setFont(QFont("Arial", 15))
            btn.setStyleSheet("""
                QRadioButton {
                    color: #1A5276;
                }
                QRadioButton::indicator {
                    width: 20px;
                    height: 20px;
                }
            """)
        self.pass_display = QTextEdit(self)
        self.pass_display.setGeometry(10, 320, 680, 60)
        self.pass_display.setFont(QFont("Consolas", 10))
        self.pass_display.setReadOnly(True)
        self.pass_display.setStyleSheet("""
            QTextEdit {
                background-color: #FFFFFF;
                border: 2px solid #5DADE2;
                border-radius: 10px;
                color: #154360;
                padding: 10px;
            }
        """)

        self.copy_btn = QPushButton("Copy Password", self)
        self.copy_btn.setGeometry(170, 430, 360, 44)
        self.copy_btn.setFont(QFont("Arial", 12, QFont.Bold))
        self.copy_btn.setStyleSheet("""
            QPushButton {
                background-color: #5DADE2;
                color: white;
                border-radius: 10px;
            }
            QPushButton:hover {
                background-color: #3498DB;
            }
        """)
        self.copy_btn.clicked.connect(self.copy_password)
        self.but1.toggled.connect(self.createpass)
        self.but2.toggled.connect(self.createpass)
        self.but3.toggled.connect(self.createpass)
    def createpass(self):
        button = self.sender()
        if button.isChecked():
            if button.text().lower() == "low":
                length = 6
                chars = string.ascii_letters
            elif button.text().lower() == "medium":
                length = 10
                chars = string.ascii_letters + string.digits
            elif button.text().lower() == "high":
                length = 16
                chars = string.ascii_letters + string.digits + string.punctuation
            else:
                return
            password = ''.join(random.choice(chars) for _ in range(length))
            self.pass_display.setText(password)
    def copy_password(self):
        password = self.pass_display.toPlainText()
        if password:
            QApplication.clipboard().setText(password)
            QMessageBox.information(self, "Copied", "Password copied to clipboard!")
        else:
            QMessageBox.warning(self, "Error", "No password to copy!")
def main():
    app = QApplication(sys.argv)
    window = Windo()
    window.show()
    sys.exit(app.exec_())
if __name__ == "__main__":
    main()
