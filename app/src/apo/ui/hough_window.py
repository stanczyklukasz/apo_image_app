"""Parametry i stan detekcji prostych dla jednego dokumentu."""

from uuid import UUID

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
)

from apo.domain.image_document import ImageDocument


class HoughWindow(QDialog):
    requested = Signal(object, int)

    def __init__(self, document: ImageDocument) -> None:
        super().__init__(None)
        self.document_id = document.document_id
        self._job: UUID | None = None
        self.setWindowTitle("Detekcja prostych (Hough)")
        self.setMinimumWidth(310)
        layout = QVBoxLayout(self)

        source = QLabel(document.name)
        source.setTextFormat(Qt.TextFormat.PlainText)
        source.setWordWrap(True)
        layout.addWidget(source)

        fields = QFormLayout()
        self.min_votes = QSpinBox()
        self.min_votes.setRange(1, document.width + document.height + 1)
        self.min_votes.setValue(max(1, min(100, min(document.width, document.height) // 2)))
        fields.addRow("Minimalna liczba &głosów", self.min_votes)
        layout.addLayout(fields)

        self.status = QLabel()
        self.status.setWordWrap(True)
        self.status.hide()
        layout.addWidget(self.status)

        buttons = QHBoxLayout()
        self.apply = QPushButton("Wykonaj - nowy obraz")
        self.apply.clicked.connect(
            lambda: self.requested.emit(self.document_id, self.min_votes.value())
        )
        buttons.addWidget(self.apply)
        close = QPushButton("Zamknij")
        close.clicked.connect(self.close)
        buttons.addWidget(close)
        layout.addLayout(buttons)
        self.min_votes.setFocus()

    def begin_job(self, token: UUID) -> None:
        self._job = token
        self.apply.setEnabled(False)
        self.min_votes.setEnabled(False)
        self.status.setText("Wykrywanie prostych…")
        self.status.show()

    def finish_job(self, token: UUID, message: str) -> None:
        if self._job == token:
            self._job = None
            self.status.setText(message)
            self.apply.setEnabled(True)
            self.min_votes.setEnabled(True)
