"""Main desktop window; image workspace will be added in later tasks."""

from PySide6.QtWidgets import QMainWindow, QWidget


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("APO")
        self.resize(1000, 700)
        self.setCentralWidget(QWidget(self))
