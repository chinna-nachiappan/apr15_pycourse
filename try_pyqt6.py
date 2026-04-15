# pyqt6_user_manager.py
import sys

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import *
from PyQt6.QtWidgets import QApplication, QWidget


from userdao import UserDao


app = QApplication(sys.argv)
window = QWidget()

window.show()
app.exec()