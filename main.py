import sys
from PyQt6.QWidgets import QApplication
from window import Window

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = window()
    ventana.show()
    sys.exit(app.exec())