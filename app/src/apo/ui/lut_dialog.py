"""Edytowalna kopia histogramu (LUT) z ręcznym wykresem i przewijaniem."""

import numpy as np
from numpy.typing import NDArray
from PySide6.QtCore import QAbstractTableModel, QModelIndex, Qt, Signal
from PySide6.QtWidgets import (
    QComboBox, QDialog, QDialogButtonBox, QHBoxLayout, QHeaderView, QLabel, QPushButton,
    QSpinBox, QTableView, QTabWidget, QVBoxLayout, QWidget,
)

from apo.domain.image_document import ImageDocument
from apo.ui.histogram_plot import HistogramPlot


class HistogramTableModel(QAbstractTableModel):
    changed = Signal()

    def __init__(self, counts: NDArray[np.int64], parent: QWidget | None = None) -> None:
        super().__init__(parent)
        if counts.shape not in ((256, 1), (256, 3)):
            raise ValueError("Oczekiwano 256 poziomów i 1 lub 3 kanałów.")
        self._original = counts.copy()
        self._working = counts.copy()

    @property
    def modified(self) -> bool:
        return not np.array_equal(self._working, self._original)

    def current_channel(self, channel: int = 0) -> NDArray[np.int64]:
        return self._working[:, channel].copy()

    def rowCount(self, parent: QModelIndex = QModelIndex()) -> int:
        return 0 if parent.isValid() else 256

    def columnCount(self, parent: QModelIndex = QModelIndex()) -> int:
        return 0 if parent.isValid() else self._working.shape[1] + 1

    def headerData(self, section: int, orientation: Qt.Orientation, role: int = Qt.ItemDataRole.DisplayRole) -> str | None:
        if role != Qt.ItemDataRole.DisplayRole:
            return None
        if orientation == Qt.Orientation.Horizontal:
            return (["Poziom", "Liczność"] if self._working.shape[1] == 1 else ["Poziom", "R", "G", "B"])[section]
        return str(section)

    def data(self, index: QModelIndex, role: int = Qt.ItemDataRole.DisplayRole) -> str | None:
        if not index.isValid() or role not in (Qt.ItemDataRole.DisplayRole, Qt.ItemDataRole.EditRole):
            return None
        if index.column() == 0:
            return str(index.row())
        return str(int(self._working[index.row(), index.column() - 1]))

    def flags(self, index: QModelIndex) -> Qt.ItemFlag:
        if not index.isValid():
            return Qt.ItemFlag.NoItemFlags
        flags = Qt.ItemFlag.ItemIsSelectable | Qt.ItemFlag.ItemIsEnabled
        return flags | Qt.ItemFlag.ItemIsEditable if index.column() > 0 else flags

    def setData(self, index: QModelIndex, value: object, role: int = Qt.ItemDataRole.EditRole) -> bool:
        if role != Qt.ItemDataRole.EditRole or not index.isValid() or index.column() == 0:
            return False
        text = str(value).strip()
        if not text.isdecimal():
            return False
        number = int(text)
        if number > np.iinfo(np.int64).max:
            return False
        self._working[index.row(), index.column() - 1] = number
        self.dataChanged.emit(index, index)
        self.changed.emit()
        return True

    def restore(self) -> None:
        self._working = self._original.copy()
        self.dataChanged.emit(self.index(0, 1), self.index(255, self.columnCount() - 1))
        self.changed.emit()


class MappingTableModel(QAbstractTableModel):
    """Osobna LUT przekształcenia jasności p→q, nie histogram liczności."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._mapping = list(range(256))

    def rowCount(self, parent: QModelIndex = QModelIndex()) -> int:
        return 0 if parent.isValid() else 256

    def columnCount(self, parent: QModelIndex = QModelIndex()) -> int:
        return 0 if parent.isValid() else 2

    def headerData(self, section: int, orientation: Qt.Orientation, role: int = Qt.ItemDataRole.DisplayRole) -> str | None:
        if role != Qt.ItemDataRole.DisplayRole:
            return None
        return ["Wejście p", "Wyjście LUT[p]"][section] if orientation == Qt.Orientation.Horizontal else str(section)

    def data(self, index: QModelIndex, role: int = Qt.ItemDataRole.DisplayRole) -> str | None:
        if not index.isValid() or role not in (Qt.ItemDataRole.DisplayRole, Qt.ItemDataRole.EditRole):
            return None
        return str(index.row() if index.column() == 0 else self._mapping[index.row()])

    def flags(self, index: QModelIndex) -> Qt.ItemFlag:
        if not index.isValid():
            return Qt.ItemFlag.NoItemFlags
        flags = Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable
        return flags | Qt.ItemFlag.ItemIsEditable if index.column() == 1 else flags

    def setData(self, index: QModelIndex, value: object, role: int = Qt.ItemDataRole.EditRole) -> bool:
        if not index.isValid() or index.column() != 1 or role != Qt.ItemDataRole.EditRole:
            return False
        text = str(value).strip()
        if not text.isdecimal() or int(text) > 255:
            return False
        self._mapping[index.row()] = int(text)
        self.dataChanged.emit(index, index)
        return True

    def restore(self) -> None:
        self._mapping = list(range(256))
        self.dataChanged.emit(self.index(0, 1), self.index(255, 1))

    def mapping(self) -> list[int]:
        return list(self._mapping)


class LutDialog(QDialog):
    mapping_applied = Signal(object)

    def __init__(self, document: ImageDocument, counts: NDArray[np.int64], parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setWindowTitle(f"Tablica LUT - {document.name}")
        self.resize(700, 680)
        self._model = HistogramTableModel(counts, self)
        layout = QVBoxLayout(self)
        tabs = QTabWidget(self)
        layout.addWidget(tabs)
        hist_tab = QWidget(tabs)
        hist_layout = QVBoxLayout(hist_tab)
        tabs.addTab(hist_tab, "Histogram - LUT liczników")
        hist_layout.addWidget(QLabel(f"Obraz: {document.name}  •  {document.width * document.height} pikseli", self))
        self.description = QLabel("Edytujesz kopię roboczą liczników - oryginalny obraz pozostaje bez zmian.", self)
        self.description.setWordWrap(True)
        hist_layout.addWidget(self.description)
        if document.pixels.ndim == 3 and document.pixels.shape[2] == 4:
            note = QLabel("Zliczane są wszystkie piksele RGB; kanał alfa jest pomijany.", self)
            note.setWordWrap(True)
            hist_layout.addWidget(note)
        channel_row = QHBoxLayout()
        channel_row.addWidget(QLabel("Kanał wykresu:", self))
        self.channel = QComboBox(self)
        self.channel.addItems(["Szarości"] if counts.shape[1] == 1 else ["R", "G", "B"])
        self.channel.currentIndexChanged.connect(self._refresh)
        channel_row.addWidget(self.channel)
        channel_row.addStretch()
        hist_layout.addLayout(channel_row)
        self.plot = HistogramPlot(self)
        hist_layout.addWidget(self.plot)
        self.table = QTableView(self)
        self.table.setModel(self._model)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.verticalHeader().hide()
        self.table.setSelectionBehavior(QTableView.SelectionBehavior.SelectRows)
        hist_layout.addWidget(self.table)
        navigation = QHBoxLayout()
        navigation.addWidget(QLabel("Poziom:", self))
        self.level = QSpinBox(self)
        self.level.setRange(0, 255)
        self.level.valueChanged.connect(self._go_to_level)
        navigation.addWidget(self.level)
        for delta in (-50, -10, -1, 1, 10, 50):
            button = QPushButton(f"{delta:+d}", self)
            button.clicked.connect(lambda checked=False, step=delta: self.level.setValue(max(0, min(255, self.level.value() + step))))
            navigation.addWidget(button)
        hist_layout.addLayout(navigation)
        buttons = QHBoxLayout()
        reset = QPushButton("Przywróć oryginalną LUT", self)
        reset.clicked.connect(self._model.restore)
        buttons.addWidget(reset)
        buttons.addStretch()
        hist_layout.addLayout(buttons)
        map_tab = QWidget(tabs)
        map_layout = QVBoxLayout(map_tab)
        tabs.addTab(map_tab, "Przekodowanie p→q (EXTRA)")
        desc = QLabel(
            "Dodatkowa LUT: zmień jasność wyjściową dla każdej z 256 wartości wejściowych. "
            "Zastosowanie tworzy nowy dokument, a oryginał pozostaje bez zmian.", map_tab
        )
        desc.setWordWrap(True)
        map_layout.addWidget(desc)
        self.mapping_model = MappingTableModel(map_tab)
        self.mapping_table = QTableView(map_tab)
        self.mapping_table.setModel(self.mapping_model)
        self.mapping_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        map_layout.addWidget(self.mapping_table)
        map_buttons = QHBoxLayout()
        map_reset = QPushButton("Przywróć identyczność", map_tab)
        map_reset.clicked.connect(self.mapping_model.restore)
        map_buttons.addWidget(map_reset)
        apply = QPushButton("Zastosuj LUT → nowy obraz", map_tab)
        apply.setEnabled(document.pixels.ndim == 2)
        apply.setToolTip("Operacja dostępna dla obrazów monochromatycznych uint8")
        apply.clicked.connect(self._apply_mapping)
        map_buttons.addWidget(apply)
        map_layout.addLayout(map_buttons)
        close_buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Close, self)
        close_buttons.rejected.connect(self.reject)
        layout.addWidget(close_buttons)
        self._model.changed.connect(self._refresh)
        self._refresh()

    def _go_to_level(self, value: int) -> None:
        index = self._model.index(value, 0)
        self.table.selectRow(value)
        self.table.scrollTo(index, QTableView.ScrollHint.PositionAtCenter)

    def _refresh(self, *args: object) -> None:
        del args
        channel = max(0, self.channel.currentIndex())
        self.plot.set_counts(self._model.current_channel(channel))
        self.description.setText(
            "ZMIENIONA KOPIA ROBOCZA - wykres odzwierciedla edycję, obraz nie jest zmieniony."
            if self._model.modified
            else "Oryginalne liczniki skopiowane do edycji - obraz źródłowy nie jest zmieniany."
        )

    def _apply_mapping(self) -> None:
        self.mapping_applied.emit(self.mapping_model.mapping())
        self.accept()
