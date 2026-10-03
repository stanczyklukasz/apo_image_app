"""Create the Qt application and run its main window."""

import sys

from PySide6.QtWidgets import QApplication

from apo.ui.main_window import MainWindow


def run_application() -> int:
    application = QApplication(sys.argv)
    application.setApplicationName("APO")

    window = MainWindow()
    window.show()

    return application.exec()
