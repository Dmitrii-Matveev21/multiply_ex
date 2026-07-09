import sys
import json
import random

from design import Ui_Form

from PyQt6.QtWidgets import QApplication, QWidget
from PyQt6.QtCore import QTimer
from PyQt6.QtGui import QPixmap, QImage
from PIL import Image


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self._setup_ui()
        self.timer = QTimer(self)
        self._bind_signals()
        self.correct_answer = None

    def _setup_ui(self):
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.ui.answer.setText('')
        self.ui.answer.setPlaceholderText("Введите ответ...")

    def _bind_signals(self):
        self.ui.Start.clicked.connect(self._logic_start_button)
        self.ui.send.clicked.connect(self._logic_check_button)
        self.timer.timeout.connect(self._logic)

    def _data_layer(self):
        pass

    def _logic(self):
        self.time_left -= 1
        self.ui.timer.setText(f"Время: {self.time_left}")
        if self.time_left <= 0:
            self.timer.stop()
            self.ui.answer.setEnabled(False)
            self.ui.question.setText("Время вышло!")

    def closeEvent(self, event):
        pass

    def generate_equal(self):
        min_v = self.ui.min_val.value()
        max_v = self.ui.max_val.value()

        number_one = random.randint(min_v, max_v)
        number_two = random.randint(min_v, max_v)
        self.correct_answer = number_one * number_two

        self.ui.question.setText(f'{number_one} x {number_two} = ?')
        self.ui.answer.setText('')

    def _logic_start_button(self):
        self.correct = 0
        self.all = 0
        self.ui.all.setText(f'Всего: {self.all}')
        self.ui.correct.setText(f'Правильно: {self.correct}')
        self.record = 0
        self.generate_equal()
        self.ui.answer.setEnabled(True)
        self.time_left = 60
        self.ui.timer.setText(f"Время: {self.time_left}")
        self.timer.start(1000)

    def _logic_check_button(self):
        user_input = self.ui.answer.text().strip()
        if user_input.isdigit():
            user_answer = int(user_input)
            self.all += 1
            self.ui.all.setText(f'Всего: {self.all}')
            if user_answer == self.correct_answer:
                self.correct += 1
                self.ui.correct.setText(f'Правильно: {self.correct}')
                self.record += 1
                record = ''.join([rec for rec in self.ui.record.text() if rec.isdigit()])
                if self.record >= int(record):
                    self.ui.record.setText(f'Рекорд: {self.record}')
                else:
                    self.record = 0

            self.generate_equal()
        else:
            return


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

