"""Create the Qt application and run its main window."""

import sys

from PySide6.QtWidgets import QApplication

from apo.application.open_image import OpenImage
from apo.application.workspace_service import WorkspaceService
from apo.infrastructure.image_io.opencv_reader import OpenCvImageReader
from apo.infrastructure.image_io.qt_writer import QtImageWriter
from apo.ui.main_window import MainWindow


def run_application() -> int:
    application = QApplication(sys.argv)
    application.setApplicationName("APO")

    service = WorkspaceService(OpenImage(OpenCvImageReader()), QtImageWriter())
    window = MainWindow(service)
    window.show()

    return application.exec()
