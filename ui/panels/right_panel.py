from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTextEdit,
    QPushButton
)


class RightPanel(QWidget):

    def __init__(self):

        super().__init__()

        layout = QVBoxLayout(self)

        self.car = QLabel("Автомобиль: —")

        self.magazine = QLabel("Журнал: —")

        self.year = QLabel("Год: —")

        self.status = QLabel("Статус: Не обработано")

        self.description = QTextEdit()

        self.description.setPlaceholderText(
            "Описание появится после распознавания..."
        )

        self.scan = QPushButton("🤖 Распознать")

        self.publish = QPushButton("📤 Опубликовать")

        layout.addWidget(self.car)

        layout.addWidget(self.magazine)

        layout.addWidget(self.year)

        layout.addWidget(self.status)

        layout.addWidget(self.description)

        layout.addWidget(self.scan)

        layout.addWidget(self.publish)