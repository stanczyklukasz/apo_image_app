"""MDI window identifying an image document and reporting its closure."""

from uuid import UUID

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QCloseEvent
from PySide6.QtWidgets import QMdiSubWindow

from apo.ui.image_view import ImageView


class DocumentWindow(QMdiSubWindow):
    closed = Signal(object)

    def __init__(self, document_id: UUID, view: ImageView) -> None:
        super().__init__()
        self.document_id = document_id
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.setWidget(view)
        self.resize(480, 360)

    def closeEvent(self, event: QCloseEvent) -> None:
        super().closeEvent(event)
        if event.isAccepted():
            self.closed.emit(self.document_id)
