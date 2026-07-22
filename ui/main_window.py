import config

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QSplitter,
    QFileDialog,
)

from core.photo_manager import PhotoManager

from ui.styles import STYLE
from ui.panels.left_panel import LeftPanel
from ui.panels.preview_panel import PreviewPanel
from ui.panels.right_panel import RightPanel
from ui.panels.log_panel import LogPanel


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.photo_manager = PhotoManager()

        self.setWindowTitle(config.APP_NAME)
        self.resize(1600, 900)
        self.setStyleSheet(STYLE)

        self.build_ui()
        self.connect_signals()

    def build_ui(self):

        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout()
        central.setLayout(layout)

        splitter = QSplitter(Qt.Horizontal)

        self.left = LeftPanel()
        self.preview = PreviewPanel()
        self.right = RightPanel()

        splitter.addWidget(self.left)
        splitter.addWidget(self.preview)
        splitter.addWidget(self.right)

        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 3)
        splitter.setStretchFactor(2, 2)

        layout.addWidget(splitter)

        self.log_panel = LogPanel()
        self.log_panel.setMaximumHeight(150)

        layout.addWidget(self.log_panel)

        self.statusBar().showMessage("Готов")

    def connect_signals(self):

        self.left.btn_add.clicked.connect(self.add_photos)
        self.left.list.currentRowChanged.connect(
            self.show_selected_photo
        )

    def add_photos(self):

        files, _ = QFileDialog.getOpenFileNames(
            self,
            "Выберите фотографии",
            "",
            "Изображения (*.jpg *.jpeg *.png *.bmp *.webp)"
        )

        if not files:
            return

        added = 0

        for file in files:

            if self.photo_manager.add_photo(file):

                photo = self.photo_manager.photos[-1]

                self.left.list.addItem(photo.filename)

                added += 1

        self.log_panel.log(
            f"Добавлено фотографий: {added}"
        )

        self.statusBar().showMessage(
            f"Всего фотографий: {self.photo_manager.count()}"
        )

    def show_selected_photo(self, row):

        if row < 0:
            return

        photo = self.photo_manager.get(row)

        self.preview.show_image(photo.path)

        self.right.car.setText(
            f"Автомобиль: {photo.car or '—'}"
        )

        self.right.magazine.setText(
            f"Журнал: {photo.magazine or '—'}"
        )

        self.right.year.setText(
            f"Год: {photo.year or '—'}"
        )

        self.right.status.setText(
            f"Статус: {photo.status}"
        )

        self.right.description.setPlainText(
            photo.description
        )