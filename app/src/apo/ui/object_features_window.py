"""Pomiary i eksport cech wybranego obiektu binarnego."""

from pathlib import Path
from uuid import UUID

from PySide6.QtCore import (
    QAbstractListModel,
    QLocale,
    QModelIndex,
    QPersistentModelIndex,
    Qt,
    Signal,
)
from PySide6.QtGui import QShowEvent
from PySide6.QtWidgets import (
    QAbstractItemView,
    QComboBox,
    QDialog,
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
)

from apo.algorithms.components import BinaryComponents
from apo.algorithms.object_features import ObjectFeatures
from apo.application.object_report import ObjectReport, describe_features
from apo.domain.image_document import ImageDocument


class ComponentChoices(QAbstractListModel):
    """Udostępnia listę składowych bez tworzenia osobnego widgetu dla każdej etykiety."""

    def __init__(self, parent: QDialog) -> None:
        super().__init__(parent)
        self._count = 0

    def set_count(self, count: int) -> None:
        self.beginResetModel()
        self._count = count
        self.endResetModel()

    def rowCount(self, parent: QModelIndex | QPersistentModelIndex | None = None) -> int:
        if parent is not None and parent.isValid():
            return 0
        return self._count + int(self._count > 1)

    def data(
        self, index: QModelIndex | QPersistentModelIndex, role: int = Qt.ItemDataRole.DisplayRole
    ) -> str | None:
        if not index.isValid() or role != Qt.ItemDataRole.DisplayRole:
            return None
        label = self.label_at(index.row())
        return "Cała maska" if label is None else f"Obiekt {label}"

    def label_at(self, row: int) -> int | None:
        if self._count == 1:
            return 1
        return row or None


class ObjectFeaturesWindow(QDialog):
    requested = Signal(object, bool)  # document UUID, dark foreground
    measurement_requested = Signal(object, object)  # document UUID, selected mask
    export_requested = Signal(object, object)  # report, target path
    highlight_changed = Signal(object)

    def __init__(self, document: ImageDocument) -> None:
        super().__init__(None)
        self.document_id = document.document_id
        self._source_name = document.name
        self._job: UUID | None = None
        self._measurement_job: UUID | None = None
        self._components: BinaryComponents | None = None
        self._report: ObjectReport | None = None
        self._opened = False
        self.setWindowTitle("Cechy obiektu")
        self.resize(470, 450)

        layout = QVBoxLayout(self)
        source = QLabel(document.name)
        source.setTextFormat(Qt.TextFormat.PlainText)
        source.setWordWrap(True)
        layout.addWidget(source)

        fields = QFormLayout()
        self.polarity = QComboBox()
        self.polarity.addItem("Jasny na ciemnym tle", False)
        self.polarity.addItem("Ciemny na jasnym tle", True)
        fields.addRow("&Polaryzacja", self.polarity)

        self._choices = ComponentChoices(self)
        self.selection = QComboBox()
        self.selection.setModel(self._choices)
        self.selection.setSizeAdjustPolicy(
            QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon
        )
        self.selection.setMinimumContentsLength(12)
        self.selection.setEnabled(False)
        fields.addRow("&Obiekt", self.selection)

        layout.addLayout(fields)

        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(("Cecha", "Wartość", "Jednostka"))
        self.table.verticalHeader().hide()
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(
            1, QHeaderView.ResizeMode.ResizeToContents
        )
        self.table.horizontalHeader().setSectionResizeMode(
            2, QHeaderView.ResizeMode.ResizeToContents
        )
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setAlternatingRowColors(True)
        layout.addWidget(self.table, 1)

        self.status = QLabel()
        self.status.setWordWrap(True)
        layout.addWidget(self.status)
        buttons = QHBoxLayout()
        buttons.addStretch(1)
        self.export = QPushButton("Zapisz CSV…")
        self.export.setEnabled(False)
        self.export.clicked.connect(self._save)
        buttons.addWidget(self.export)
        close = QPushButton("Zamknij")
        close.clicked.connect(self.reject)
        buttons.addWidget(close)
        layout.addLayout(buttons)

        self.polarity.currentIndexChanged.connect(self._request)
        self.selection.currentIndexChanged.connect(self._select)

    def showEvent(self, event: QShowEvent) -> None:
        super().showEvent(event)
        if not self._opened:
            self._opened = True
            self._request()

    def begin_job(self, token: UUID) -> None:
        self._job = token
        self._components = None
        self._choices.set_count(0)
        self.selection.setEnabled(False)
        self.polarity.setEnabled(False)
        self._clear_measurement()
        self.status.setText("Wyszukiwanie obiektów…")
        self.highlight_changed.emit(None)

    def finish_job(self, token: UUID, result: BinaryComponents | str) -> None:
        if self._job != token:
            return
        self._job = None
        self.polarity.setEnabled(True)
        if isinstance(result, str):
            self.status.setText(result)
            return
        if result.count == 0:
            self.status.setText("Brak obiektu dla wybranej polaryzacji.")
            return

        self._components = result
        self.status.clear()
        self.selection.setEnabled(result.count > 1)
        previous = self.selection.blockSignals(True)
        self._choices.set_count(result.count)
        self.selection.setCurrentIndex(0)
        self.selection.blockSignals(previous)
        self._select(0)

    def _request(self, _index: int = 0) -> None:
        if self._job is None:
            self.requested.emit(self.document_id, bool(self.polarity.currentData()))

    def _select(self, row: int) -> None:
        if self._components is not None and row >= 0:
            label = self._choices.label_at(row)
            mask = self._components.mask(label)
            self.highlight_changed.emit(mask)
            self.measurement_requested.emit(self.document_id, mask)

    def _clear_measurement(self) -> None:
        self._measurement_job = None
        self._report = None
        self.table.setRowCount(0)
        self.export.setEnabled(False)

    def begin_measurement(self, token: UUID) -> None:
        self._clear_measurement()
        self._measurement_job = token
        self.status.setText("Obliczanie cech…")

    def finish_measurement(self, token: UUID, result: ObjectFeatures | str) -> None:
        if self._measurement_job != token:
            return
        self._measurement_job = None
        if isinstance(result, str):
            self.status.setText(result)
            return

        report = ObjectReport(
            self._source_name,
            self.selection.currentText(),
            self.polarity.currentText(),
            describe_features(result),
        )
        self._report = report
        self.table.setRowCount(len(report.measurements))
        locale = QLocale()
        for row, feature in enumerate(report.measurements):
            value = (
                str(feature.value)
                if isinstance(feature.value, int)
                else locale.toString(feature.value, "g", 9)
            )
            for column, text in enumerate((feature.title, value, feature.unit)):
                self.table.setItem(row, column, QTableWidgetItem(text))
        self.status.clear()
        self.export.setEnabled(True)

    def _save(self) -> None:
        report = self._report
        if report is None:
            return
        suggested = f"{Path(self._source_name).stem}_cechy.csv"
        dialog = QFileDialog(self, "Zapisz cechy obiektu")
        dialog.setAcceptMode(QFileDialog.AcceptMode.AcceptSave)
        dialog.setNameFilter("CSV (*.csv)")
        dialog.setDefaultSuffix("csv")
        dialog.selectFile(suggested)
        if dialog.exec() and (files := dialog.selectedFiles()):
            self.export_requested.emit(report, Path(files[0]))
        dialog.deleteLater()
