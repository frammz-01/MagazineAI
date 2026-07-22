from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QListWidget
)

from PySide6.QtCore import QSize


class LeftPanel(QWidget):

    def __init__(self):

        super().__init__()

        layout = QVBoxLayout(self)

        title = QLabel("📂 Фотографии")

        self.list = QListWidget()

        self.list.setIconSize(QSize(128,128))

        self.list.setSpacing(8)

        self.btn_add = QPushButton("Добавить фотографии")

        self.btn_remove = QPushButton("Удалить выбранную")

        layout.addWidget(title)

        layout.addWidget(self.list)

        layout.addWidget(self.btn_add)

        layout.addWidget(self.btn_remove)