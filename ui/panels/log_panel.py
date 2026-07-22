from PySide6.QtWidgets import QTextEdit


class LogPanel(QTextEdit):

    def __init__(self):

        super().__init__()

        self.setReadOnly(True)

        self.append("Magazine AI запущен")

    def log(self, text):

        self.append("✔ " + text)