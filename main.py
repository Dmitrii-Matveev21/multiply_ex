import base64
import json
import os
import random
import sys

from PIL import Image, ImageDraw
from PyQt6.QtCore import QTimer
from PyQt6.QtGui import QPixmap, QImage
from PyQt6.QtWidgets import QApplication, QWidget, QMessageBox

from design import Ui_Form


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.reply = None
        self._setup_ui()
        self._data_layer()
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
        self.ui.send.setShortcut("Return")
        self.ui.Start.setShortcut("Ctrl+S")

    def _data_layer(self):
        os.makedirs(os.path.join(os.path.dirname(__file__), 'data'), exist_ok=True)
        try:
            with open(os.path.join(os.path.dirname(__file__), 'data', 'record.json'), 'rb') as data:
                encrypted_bytes = data.read()
                decrypted_bytes = base64.b64decode(encrypted_bytes)
                json_string = decrypted_bytes.decode('utf-8')
                try:
                    self.high_score = json.loads(json_string)['high_score']
                    self.ui.record.setText(f'Рекорд: {self.high_score}')
                except KeyError:
                    self.high_score = 0
        except FileNotFoundError:
            with open(os.path.join(os.path.dirname(__file__), 'data', 'record.json'), 'wb') as data:
                data_is = json.dumps({'high_score': 0}).encode('utf-8')
                data.write(base64.b64encode(data_is))
                self.high_score = 0

    def _logic(self):
        self.time_left -= 1
        self.ui.timer.setText(f"Время: {self.time_left}")
        if self.time_left <= 0:
            self.timer.stop()
            self.ui.answer.setEnabled(False)
            self.ui.question.setText("Время вышло!")

    def closeEvent(self, event):
        self.reply = QMessageBox.question(self, 'EXIT', 'Are you sure?',
                                          (QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No))
        if self.reply == QMessageBox.StandardButton.Yes:
            self._save_record()
            event.accept()
        else:
            event.ignore()

    def generate_equal(self):
        min_v = self.ui.min_val.value()
        max_v = self.ui.max_val.value()

        number_one = random.randint(min_v, max_v)
        number_two = random.randint(min_v, max_v)
        self.correct_answer = number_one * number_two

        self.ui.question.setText(f'{number_one} x {number_two} = ?')
        self.ui.answer.setText('')

        self._generate_visual_hint(number_one, number_two)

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
                if self.correct > self.high_score:
                    self.high_score = self.correct
                    self.ui.record.setText(f'Рекорд: {self.high_score}')

            self.generate_equal()
        else:
            return

    def _save_record(self):
        file_path = os.path.join(os.path.dirname(__file__), 'data', 'record.json')
        print(self.high_score)
        try:
            with open(file_path, 'wb') as data:
                data_is = json.dumps({'high_score': self.high_score}).encode('utf-8')
                data.write(base64.b64encode(data_is))
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Не удалось сохранить рекорд на диск!\nОшибка: {e}')

    def _generate_visual_hint(self, factor1, factor2):
        if 0 < factor1 <= 15 and 0 < factor2 <= 15:
            img = Image.new("RGB", (300, 300), "#ffffff")
            draw = ImageDraw.Draw(img)
            margin = 20
            slot_w = (300 - 2 * margin) / factor2
            slot_h = (300 - 2 * margin) / factor1
            radius = min(slot_w, slot_h) * 0.35
            for r in range(factor1):
                for c in range(factor2):
                    cx = margin + (c + 0.5) * slot_w
                    cy = margin + (r + 0.5) * slot_h
                    draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill="#4CAF50")
            import io
            byte_array = io.BytesIO()
            img.save(byte_array, format='PNG')
            q_image = QImage.fromData(byte_array.getvalue())
            pixmap = QPixmap.fromImage(q_image)
            self.ui.playground.setPixmap(pixmap)
        else:
            self.ui.playground.clear()
            self.ui.playground.setText("Пример слишком большой для визуализации\nили содержит 0")
            self.ui.playground.setStyleSheet("color: gray; font-size: 12px;")
            return


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
