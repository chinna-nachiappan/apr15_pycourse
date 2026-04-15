#pyqt6

import sys

from PyQt6.QtCore import Qt

from PyQt6.QtWidgets import QApplication, QWidget

app = QApplication(sys.argv)
window = QWidget()

window.show()
app.exec()

