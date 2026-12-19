"""Własne natywne okno Windows dla jednego dokumentu obrazu."""

from __future__ import annotations

from collections.abc import Callable
from uuid import UUID

from PySide6.QtCore import QEvent, Qt, Signal
from PySide6.QtGui import QAction, QCloseEvent, QKeySequence
from PySide6.QtWidgets import QDoubleSpinBox, QMainWindow, QToolBar, QWidget

from apo.domain.image_document import ImageDocument
from apo.ui.image_view import ImageView


class ImageWindow(QMainWindow):
    closed = Signal(object)
    activated = Signal(object)

    def __init__(
        self, document: ImageDocument, commands: dict[str, Callable[..., None]]
    ) -> None:
        super().__init__(None)
        self.document_id: UUID = document.document_id
        self._is_grayscale = document.pixels.ndim == 2
        self._restore_maximized = False
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, True)
        self.setWindowTitle(document.name)
        self.resize(690, 530)
        self.view = ImageView(self)
        self.view.set_image(document.pixels)
        self.setCentralWidget(self.view)
        self._build_menu(commands)
        self.statusBar().showMessage(f"{document.width} × {document.height} px | 8-bit | {document.name}")
        self.view.scale_changed.connect(self._scale_changed)

    def _build_menu(self, commands: dict[str, Callable[..., None]]) -> None:
        file_menu = self.menuBar().addMenu("Plik")
        self._action(file_menu, "Otwórz…", "Ctrl+O", commands["open"])
        self._action(file_menu, "Zapisz", "Ctrl+S", commands["save"])
        self._action(file_menu, "Zapisz jako…", "Ctrl+Shift+S", commands["save_as"])
        self._action(file_menu, "Zamknij obraz", "Ctrl+W", self.close)
        image_menu = self.menuBar().addMenu("Obraz")
        self._action(image_menu, "Duplikuj obraz", "Ctrl+D", commands["duplicate"])
        analysis = self.menuBar().addMenu("Analiza")
        histogram_title = (
            "Histogram i progowanie…" if self._is_grayscale else "Histogramy kanałów…"
        )
        self._action(analysis, histogram_title, "Ctrl+H", commands["histogram"])
        self._action(analysis, "Tablica LUT…", "Ctrl+L", commands["lut"])
        transformations = self.menuBar().addMenu("Przekształcenia")
        transformations.setEnabled(self._is_grayscale)
        transformations.setToolTip("Przekształcenia są dostępne dla obrazów w skali szarości.")
        self._action(transformations, "Negacja…", None, commands["negate"])
        self._action(transformations, "Redukcja poziomów szarości…", None, commands["requantize"])
        self._action(transformations, "Rozciąganie histogramu…", None, commands["stretch"])
        self._action(transformations, "Wyrównywanie histogramu…", None, commands["equalize"])
        transformations.addSeparator()
        self._action(transformations, "Wszystkie przekształcenia…", None, commands["operations"])
        lab2_menu = self.menuBar().addMenu("Arytmetyka i filtry")
        lab2_menu.setEnabled(self._is_grayscale)
        self._action(lab2_menu, "Wszystkie operacje…", None, lambda: commands["lab2"]())
        lab2_menu.addSeparator()
        for caption, key in (
            ("Mnożenie przez liczbę…", "mul_const"),
            ("Różnica A - B…", "diff"),
            ("Różnica bezwzględna…", "abs_diff"),
        ):
            self._action(
                lab2_menu, caption, None, lambda _checked=False, key=key: commands["lab2"](key)
            )
        lab2_menu.addSeparator()
        for caption, key in (
            ("Wygładzanie…", "smooth"),
            ("Wyostrzanie…", "sharpen"),
            ("Kirsch - detekcja kierunkowa…", "kirsch"),
            ("Sobel - detekcja krawędzi…", "sobel"),
        ):
            self._action(
                lab2_menu, caption, None, lambda _checked=False, key=key: commands["lab2"](key)
            )
        lab3_menu = self.menuBar().addMenu("Segmentacja")
        for caption, key in (
            ("Rozciąganie między zakresami…", "lab3_stretch"),
            ("Progowanie dwoma progami…", "threshold_range"),
            ("Progowanie Otsu", "otsu"),
            ("Progowanie adaptacyjne…", "adaptive_threshold"),
        ):
            self._action(lab3_menu, caption, None, commands[key]).setEnabled(self._is_grayscale)
        self._action(lab3_menu, "Segmentacja GrabCut…", None, commands["grabcut"])
        morphology = self._action(lab3_menu, "Morfologia…", None, commands["lab3"])
        morphology.setEnabled(self._is_grayscale)
        skeleton = self._action(lab3_menu, "Szkieletyzacja", None, commands["skeletonize"])
        skeleton.setEnabled(self._is_grayscale)
        lab4_menu = self.menuBar().addMenu("Analiza kształtu")
        self._action(lab4_menu, "Cechy obiektu…", None, commands["object_features"])
        self._action(lab4_menu, "Detekcja prostych (Hough)…", None, commands["hough"])
        view = self.menuBar().addMenu("Widok")
        self._action(view, "Dopasuj do okna", "Ctrl+0", self.view.fit)
        self._action(view, "Oryginalny rozmiar 100%", "Ctrl+1", self.view.original)
        self._action(view, "Powiększ", "Ctrl++", lambda: self.view.zoom(1.25))
        self._action(view, "Pomniejsz", "Ctrl+-", lambda: self.view.zoom(0.8))
        self._action(view, "Pełny ekran", "F11", self.toggle_fullscreen)

        toolbar = QToolBar("Widok obrazu", self)
        toolbar.setMovable(False)
        self.addToolBar(toolbar)
        self._action(toolbar, "-", None, lambda: self.view.zoom(0.8))
        self._action(toolbar, "+", None, lambda: self.view.zoom(1.25))
        self._action(toolbar, "100%", None, self.view.original)
        self._action(toolbar, "Dopasuj", None, self.view.fit)
        toolbar.addSeparator()
        self.scale = QDoubleSpinBox(self)
        self.scale.setSuffix(" %")
        self.scale.setRange(1, 1600)
        self.scale.setDecimals(1)
        self.scale.setSingleStep(10)
        self.scale.setValue(self.view.percent)
        self.scale.setToolTip("Wpisz dowolną skalę, np. 73%")
        self.scale.valueChanged.connect(self.view.set_scale)
        toolbar.addWidget(self.scale)
        self._action(toolbar, "Pełny ekran", None, self.toggle_fullscreen)

    @staticmethod
    def _action(
        menu: QWidget, title: str, shortcut: str | None, callback: Callable[[], object]
    ) -> QAction:
        action = QAction(title, menu)
        if shortcut:
            action.setShortcut(QKeySequence(shortcut))
        action.triggered.connect(callback)
        menu.addAction(action)
        return action

    def _scale_changed(self, percent: float) -> None:
        previous = self.scale.blockSignals(True)
        self.scale.setValue(max(1, min(1600, percent)))
        self.scale.blockSignals(previous)

    def toggle_fullscreen(self) -> None:
        if self.isFullScreen():
            if self._restore_maximized:
                self.showMaximized()
            else:
                self.showNormal()
        else:
            self._restore_maximized = self.isMaximized()
            self.showFullScreen()

    def keyPressEvent(self, event) -> None:
        if event.key() == Qt.Key.Key_Escape and self.isFullScreen():
            self.toggle_fullscreen()
            event.accept()
            return
        super().keyPressEvent(event)

    def changeEvent(self, event) -> None:
        if event.type() == QEvent.Type.ActivationChange and self.isActiveWindow():
            self.activated.emit(self.document_id)
        super().changeEvent(event)

    def closeEvent(self, event: QCloseEvent) -> None:
        super().closeEvent(event)
        if event.isAccepted():
            self.closed.emit(self.document_id)
