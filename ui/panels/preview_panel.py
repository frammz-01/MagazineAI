from PySide6.QtWidgets import QLabel
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap


class PreviewPanel(QLabel):

    def __init__(self):
        super().__init__()

        self.setAlignment(Qt.AlignCenter)
        self.setText("Предпросмотр")

        self.setMinimumSize(700, 500)

        self.setStyleSheet("""
        QLabel{
            background:#2b2b2b;
            color:white;
            border:1px solid #555;
        }
        """)

    def show_image(self, path):

        pixmap = QPixmap(path)

        if pixmap.isNull():
            self.setText("Не удалось открыть изображение")
            return

        self.setPixmap(
            pixmap.scaled(
                self.size(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
        )

    def resizeEvent(self, event):
        if self.pixmap():
            self.setPixmap(
                self.pixmap().scaled(
                    self.size(),
                    Qt.KeepAspectRatio,
                    Qt.SmoothTransformation
                )
            )
        super().resizeEvent(event)