"""Desktop application bootstrap - launcher and independent native windows."""

import sys

from PySide6.QtCore import QSettings
from PySide6.QtWidgets import QApplication

from apo.application.open_image import OpenImage
from apo.application.workspace_service import WorkspaceService
from apo.infrastructure.image_io.opencv_reader import OpenCvImageReader
from apo.infrastructure.image_io.qt_writer import QtImageWriter
from apo.infrastructure.object_report_csv import write_object_report
from apo.ui.main_window import MainWindow
from apo.ui.theme import apply_dark_theme


def run_application() -> int:
    application = QApplication(sys.argv)
    application.setApplicationName("APO")
    application.setQuitOnLastWindowClosed(False)
    apply_dark_theme(application)

    service = WorkspaceService(
        OpenImage(OpenCvImageReader()), QtImageWriter(), object_report_writer=write_object_report
    )
    window = MainWindow(service, settings=QSettings("APO", "APO Studio", application))
    window.show()
    return application.exec()
