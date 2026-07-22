from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout
)

from PySide6.QtGui import QPixmap

from PySide6.QtCore import Qt


class PhotoItem(QWidget):

    def __init__(self, photo):

        super().__init__()

        self.photo = photo

        layout = QVBoxLayout(self)

        self.image = QLabel()

        self.image.setAlignment(Qt.AlignCenter)

        self.image.setFixedSize(130,130)

        pix = QPixmap(photo.path)

        if not pix.isNull():

            self.image.setPixmap(
                pix.scaled(
                    120,
                    120,
                    Qt.KeepAspectRatio,
                    Qt.SmoothTransformation
                )
            )

        self.filename = QLabel(photo.filename)

        self.filename.setWordWrap(True)

        self.status = QLabel(photo.status)

        layout.addWidget(self.image)

        layout.addWidget(self.filename)

        layout.addWidget(self.status)