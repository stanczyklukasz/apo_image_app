"""Własne natywne okno Windows dla jednego dokumentu obrazu."""

from __future__ import annotations

from collections.abc import Callable
from functools import partial
from uuid import UUID

from PySide6.QtCore import QEvent, Qt, Signal
from PySide6.QtGui import QAction, QActionGroup, QCloseEvent, QKeySequence
from PySide6.QtWidgets import QDoubleSpinBox, QMainWindow, QMenu, QToolBar, QWidget

from apo.domain.image_document import ImageDocument
from apo.ui.image_view import ImageView


class ImageWindow(QMainWindow):
    closed = Signal(object)
    activated = Signal(object)

    def __init__(
        self,
        document: ImageDocument,
        commands: dict[str, Callable[..., None]],
        *,
        lab_menu_enabled: bool,
        change_menu_layout: Callable[[bool], None],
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
        self._build_menu(commands, change_menu_layout)
        self.set_lab_menu_enabled(lab_menu_enabled)
        self.statusBar().showMessage(
            f"{document.width} × {document.height} px | 8-bit | {document.name}"
        )
        self.view.scale_changed.connect(self._scale_changed)

    def _build_menu(
        self, commands: dict[str, Callable[..., None]], change_menu_layout: Callable[[bool], None]
    ) -> None:
        file_menu = self.menuBar().addMenu("Plik")
        self._action(file_menu, "Otwórz…", "Ctrl+O", commands["open"])
        self._action(file_menu, "Zapisz", "Ctrl+S", commands["save"])
        self._action(file_menu, "Zapisz jako…", "Ctrl+Shift+S", commands["save_as"])
        self._action(file_menu, "Zamknij obraz", "Ctrl+W", self.close)
        image_menu = self.menuBar().addMenu("Obraz")
        self._action(image_menu, "Duplikuj obraz", "Ctrl+D", commands["duplicate"])

        self._general_menu_actions: list[QAction] = []
        self._lab_menu_actions: list[QAction] = []
        self._build_operation_menus(commands)

        view = self.menuBar().addMenu("Widok")
        self._action(view, "Dopasuj do okna", "Ctrl+0", self.view.fit)
        self._action(view, "Oryginalny rozmiar 100%", "Ctrl+1", self.view.original)
        self._action(view, "Powiększ", "Ctrl++", lambda: self.view.zoom(1.25))
        self._action(view, "Pomniejsz", "Ctrl+-", lambda: self.view.zoom(0.8))
        self._action(view, "Pełny ekran", "F11", self.toggle_fullscreen)
        view.addSeparator()
        layout_menu = view.addMenu("Układ menu")
        layout_group = QActionGroup(layout_menu)
        self._general_layout = self._action(
            layout_menu, "Menu ogólne", None, partial(change_menu_layout, False)
        )
        self._lab_layout = self._action(
            layout_menu, "Menu LAB", None, partial(change_menu_layout, True)
        )
        for action in (self._general_layout, self._lab_layout):
            action.setCheckable(True)
            layout_group.addAction(action)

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

    def _build_operation_menus(self, commands: dict[str, Callable[..., None]]) -> None:
        bar = self.menuBar()
        self._analysis = QMenu("Analiza", self)
        histogram_title = "Histogram i progowanie…" if self._is_grayscale else "Histogramy kanałów…"
        self._action(self._analysis, histogram_title, "Ctrl+H", commands["histogram"])
        self._action(self._analysis, "Tablica LUT…", "Ctrl+L", commands["lut"])

        self._transforms = bar.addMenu("Przekształcenia")
        self._transforms.setToolTip("Przekształcenia są dostępne dla obrazów w skali szarości.")
        self._analysis_separator = self._transforms.addSeparator()
        self._lab_menu_actions.append(self._analysis_separator)
        for caption, key in (
            ("Negacja…", "negate"),
            ("Redukcja poziomów szarości…", "requantize"),
            ("Rozciąganie histogramu…", "stretch"),
            ("Wyrównywanie histogramu…", "equalize"),
        ):
            self._action(self._transforms, caption, None, commands[key]).setEnabled(
                self._is_grayscale
            )
        self._general_menu_actions.extend(
            (
                self._transforms.addSeparator(),
                self._action(
                    self._transforms, "Wszystkie przekształcenia…", None, commands["operations"]
                ),
            )
        )

        self._build_lab2_menu(commands["lab2"])

        self._segmentation = bar.addMenu("Segmentacja")
        for caption, key in (
            ("Rozciąganie między zakresami…", "lab3_stretch"),
            ("Progowanie dwoma progami…", "threshold_range"),
            ("Progowanie Otsu", "otsu"),
            ("Progowanie adaptacyjne…", "adaptive_threshold"),
            ("Segmentacja GrabCut…", "grabcut"),
            ("Morfologia…", "lab3"),
            ("Szkieletyzacja", "skeletonize"),
        ):
            self._action(self._segmentation, caption, None, commands[key]).setEnabled(
                self._is_grayscale or key == "grabcut"
            )
        self._shape = bar.addMenu("Analiza kształtu")
        self._action(self._shape, "Cechy obiektu…", None, commands["object_features"])
        self._action(self._shape, "Detekcja prostych (Hough)…", None, commands["hough"])

    def _build_lab2_menu(self, open_operation: Callable[..., None]) -> None:
        self._arithmetic = self.menuBar().addMenu("Arytmetyka i filtry")
        self._arithmetic.setEnabled(self._is_grayscale)
        self._general_menu_actions.extend(
            (
                self._action(
                    self._arithmetic, "Wszystkie operacje…", None, lambda: open_operation()
                ),
                self._arithmetic.addSeparator(),
            )
        )

        def add_actions(parent: QMenu, entries: tuple[tuple[str, str], ...]) -> list[QAction]:
            return [
                self._action(parent, title, None, partial(open_operation, key))
                for title, key in entries
            ]

        self._lab_menu_actions.extend(
            add_actions(
                self._arithmetic,
                (
                    ("Dodaj 2-5 obrazów…", "add_images"),
                    ("Dodaj liczbę do obrazu…", "add_const"),
                ),
            )
        )
        add_actions(
            self._arithmetic,
            (
                ("Mnożenie przez liczbę…", "mul_const"),
                ("Różnica A - B…", "diff"),
                ("Różnica bezwzględna…", "abs_diff"),
            ),
        )
        logic = self._arithmetic.addMenu("Logika i maski")
        self._lab_menu_actions.append(logic.menuAction())
        add_actions(
            logic,
            (
                ("NOT…", "not"),
                ("AND…", "and"),
                ("OR…", "or"),
                ("XOR…", "xor"),
                ("Konwertuj maskę 0/1 na 0/255…", "mask_8"),
                ("Konwertuj maskę 0/255 na 0/1…", "mask_bin"),
            ),
        )
        self._arithmetic.addSeparator()
        add_actions(
            self._arithmetic,
            (
                ("Wygładzanie…", "smooth"),
                ("Wyostrzanie…", "sharpen"),
                ("Kirsch - detekcja kierunkowa…", "kirsch"),
                ("Sobel - detekcja krawędzi…", "sobel"),
            ),
        )
        self._lab_menu_actions.extend(
            add_actions(
                self._arithmetic,
                (("Mediana…", "median"), ("Canny - detekcja krawędzi…", "canny")),
            )
        )

    def set_lab_menu_enabled(self, enabled: bool) -> None:
        bar = self.menuBar()
        analysis_action = self._analysis.menuAction()
        if enabled:
            bar.removeAction(analysis_action)
            self._transforms.insertMenu(self._analysis_separator, self._analysis)
        else:
            self._transforms.removeAction(analysis_action)
            bar.insertMenu(self._transforms.menuAction(), self._analysis)

        self._transforms.setTitle("LAB 1" if enabled else "Przekształcenia")
        self._transforms.setEnabled(enabled or self._is_grayscale)
        self._arithmetic.setTitle("LAB 2" if enabled else "Arytmetyka i filtry")
        self._segmentation.setTitle("LAB 3" if enabled else "Segmentacja")
        self._shape.setTitle("LAB 4" if enabled else "Analiza kształtu")
        for action in self._general_menu_actions:
            action.setVisible(not enabled)
        for action in self._lab_menu_actions:
            action.setVisible(enabled)
        (self._lab_layout if enabled else self._general_layout).setChecked(True)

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
