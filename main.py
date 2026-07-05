import sys
import json

from design import Ui_Form

from PyQt6.QtWidgets import QApplication, QWidget
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QImage
from PIL import Image


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self._setup_ui()

    def _setup_ui(self):
        self.ui = Ui_Form()
        self.ui.setupUi(self)


    def _bind_signals(self):
        pass

    def _data_layer(self):
        pass

    def _logic(self):
        pass

    def closeEvent(self, event):
        pass


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

