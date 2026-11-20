"""Niewielki launcher APO. Dokumenty otwierają się w osobnych oknach systemowych."""

from __future__ import annotations

from uuid import UUID

from PySide6.QtCore import Qt
from PySide6.QtGui import QAction, QCloseEvent, QKeySequence
from PySide6.QtWidgets import (
    QApplication, QCheckBox, QHBoxLayout, QLabel, QListWidget, QListWidgetItem,
    QMainWindow, QMessageBox, QPushButton, QVBoxLayout, QWidget,
)

from apo.application.workspace_service import WorkspaceService
from apo.ui.window_manager import WindowManager


class MainWindow(QMainWindow):
    """Launcher zarządzający WindowManager bez osadzania QMdiArea."""

    def __init__(self, service: WorkspaceService) -> None:
        super().__init__()
        self._service = service
        self.manager = WindowManager(service, self)
        self.setWindowTitle("APO — centrum sterowania")
        self.resize(485, 510)
        self.setMinimumSize(390, 370)
        self._build_ui()
        self._build_menus()
        self.manager.changed.connect(self._refresh)
        self._refresh()

    def _build_ui(self) -> None:
        center = QWidget(self)
        layout = QVBoxLayout(center)
        layout.addWidget(QLabel("APO  •  Algorytmy Przetwarzania Obrazów"))
        hint = QLabel("Każdy obraz ma własne okno. Wybierz dokument, a następnie narzędzie.")
        hint.setWordWrap(True)
        layout.addWidget(hint)
        row = QHBoxLayout()
        self.open_button = QPushButton("Otwórz obrazy…")
        self.open_button.clicked.connect(self.manager.open_dialog)
        row.addWidget(self.open_button)
        self.activate_button = QPushButton("Aktywuj okno")
        self.activate_button.clicked.connect(self._activate_selected)
        row.addWidget(self.activate_button)
        layout.addLayout(row)
        layout.addWidget(QLabel("Otwarte dokumenty:"))
        self.documents = QListWidget(self)
        self.documents.setAlternatingRowColors(True)
        self.documents.currentItemChanged.connect(self._selection_changed)
        self.documents.itemDoubleClicked.connect(lambda _item: self._activate_selected())
        layout.addWidget(self.documents)
        row = QHBoxLayout()
        self.duplicate_button = QPushButton("Duplikuj")
        self.duplicate_button.clicked.connect(self._duplicate_selected)
        row.addWidget(self.duplicate_button)
        self.save_button = QPushButton("Zapisz")
        self.save_button.clicked.connect(self._save_selected)
        row.addWidget(self.save_button)
        self.close_button = QPushButton("Zamknij obraz")
        self.close_button.clicked.connect(self._close_selected)
        row.addWidget(self.close_button)
        layout.addLayout(row)
        row = QHBoxLayout()
        self.hist_button = QPushButton("Histogram i progowanie")
        self.hist_button.clicked.connect(self._show_histogram)
        row.addWidget(self.hist_button)
        self.lut_button = QPushButton("Tablica LUT")
        self.lut_button.clicked.connect(self._show_lut)
        row.addWidget(self.lut_button)
        layout.addLayout(row)
        self.operations_button = QPushButton("Operacje punktowe LAB 1…")
        self.operations_button.clicked.connect(self._show_operations)
        layout.addWidget(self.operations_button)
        self.link_zoom = QCheckBox("Synchronizuj powiększenie i przesuwanie otwartych obrazów")
        self.link_zoom.setToolTip("Synchronizacja widoków; nie zmienia pikseli obrazów")
        self.link_zoom.toggled.connect(self.manager.set_link_enabled)
        layout.addWidget(self.link_zoom)
        self.help_label = QLabel("Zoom: Ctrl + kółko  •  Ctrl+0 dopasuj  •  Ctrl+1 100%  •  F11 pełny ekran")
        self.help_label.setWordWrap(True)
        layout.addWidget(self.help_label)
        self.setCentralWidget(center)
        self.statusBar().showMessage("Gotowy")

    def _action(self, menu, title: str, shortcut: str | None, callback):
        action = QAction(title, self)
        if shortcut:
            action.setShortcut(QKeySequence(shortcut))
        action.triggered.connect(callback)
        menu.addAction(action)
        return action

    def _build_menus(self) -> None:
        file_menu = self.menuBar().addMenu("Plik")
        self._action(file_menu, "Otwórz…", "Ctrl+O", self.manager.open_dialog)
        self._action(file_menu, "Zapisz", "Ctrl+S", self._save_selected)
        self._action(file_menu, "Zapisz jako…", "Ctrl+Shift+S", self._save_as_selected)
        self._action(file_menu, "Zakończ", None, self.close)
        image_menu = self.menuBar().addMenu("Obraz")
        self._action(image_menu, "Duplikuj", "Ctrl+D", self._duplicate_selected)
        self._action(image_menu, "Histogram i progowanie…", "Ctrl+H", self._show_histogram)
        self._action(image_menu, "Tablica LUT…", "Ctrl+L", self._show_lut)
        self._action(image_menu, "Operacje punktowe…", None, self._show_operations)
        windows_menu = self.menuBar().addMenu("Okna")
        self._action(windows_menu, "Aktywuj wybrany", None, self._activate_selected)
        self._action(windows_menu, "Obok siebie / siatka", None, lambda: self.manager.arrange("tile"))
        self._action(windows_menu, "Kaskadowo", None, lambda: self.manager.arrange("cascade"))
        self._action(windows_menu, "Zamknij wszystkie obrazy", None, self.manager.close_all)
        about_action = QAction("O programie", self)
        about_action.triggered.connect(self._show_about)
        self.menuBar().addAction(about_action)

    def selected_id(self) -> UUID | None:
        item = self.documents.currentItem()
        if item is None:
            return None
        doc_id = item.data(Qt.ItemDataRole.UserRole)
        return doc_id if doc_id in self.manager.images else None

    def _selection_changed(self, item: QListWidgetItem | None, old: QListWidgetItem | None) -> None:
        del old
        if item is not None:
            doc_id = item.data(Qt.ItemDataRole.UserRole)
            if doc_id in self.manager.images:
                self._service.select(doc_id)
        self._set_enabled()

    def _set_enabled(self) -> None:
        enabled = self.selected_id() is not None
        for button in (
            self.activate_button, self.duplicate_button, self.save_button, self.close_button,
            self.hist_button, self.lut_button, self.operations_button,
        ):
            button.setEnabled(enabled)

    def _refresh(self) -> None:
        active = self._service.workspace.active_document
        selected_id = active.document_id if active is not None else None
        self.documents.blockSignals(True)
        try:
            self.documents.clear()
            for doc in self._service.workspace.documents:
                channel = "Szarości" if doc.pixels.ndim == 2 else "RGB" if doc.pixels.shape[2] == 3 else "RGBA"
                item = QListWidgetItem(f"{doc.name}  •  {doc.width}×{doc.height}  •  {channel}")
                item.setData(Qt.ItemDataRole.UserRole, doc.document_id)
                self.documents.addItem(item)
                if doc.document_id == selected_id:
                    self.documents.setCurrentItem(item)
        finally:
            self.documents.blockSignals(False)
        self._set_enabled()
        count = len(self.manager.images)
        self.statusBar().showMessage(
            f"Otwarte obrazy: {count}  •  " + ("Trwa obliczanie…" if self.manager.busy else "Gotowy")
        )

    def _selected_call(self, function) -> None:
        doc_id = self.selected_id()
        if doc_id is not None:
            function(doc_id)

    def _activate_selected(self) -> None:
        self._selected_call(self.manager.activate)

    def _duplicate_selected(self) -> None:
        self._selected_call(self.manager.duplicate)

    def _save_selected(self) -> None:
        self._selected_call(self.manager.save)

    def _save_as_selected(self) -> None:
        self._selected_call(self.manager.save_as)

    def _close_selected(self) -> None:
        self._selected_call(self.manager.close_image)

    def _show_histogram(self) -> None:
        self._selected_call(self.manager.show_histogram)

    def _show_lut(self) -> None:
        self._selected_call(self.manager.show_lut)

    def _show_operations(self) -> None:
        self._selected_call(self.manager.show_operations)

    def _show_about(self) -> None:
        QMessageBox.about(
            self,
            "O programie",
            "Aplikacja została wykonana w ramach zajęć APO (Algorytmy Przetwarzania Obrazów) "
            "w semestrze zimowym 2026-2027 na Akademia WIT\n"
            "Prowadząca: dr hab. Korzyńska Anna\n"
            "Autorem kodu aplikacji jest: Łukasz Stańczyk (nr. indeksu: 17821)",
        )

    def closeEvent(self, event: QCloseEvent) -> None:
        if self.manager.busy:
            QMessageBox.information(self, "Trwają obliczenia", "Zaczekaj na zakończenie operacji przed zamknięciem aplikacji.")
            event.ignore()
            return
        if self.manager.images:
            result = QMessageBox.question(
                self, "Zakończyć APO?", "Zamknąć wszystkie otwarte okna i zakończyć aplikację?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No,
            )
            if result != QMessageBox.StandardButton.Yes:
                event.ignore()
                return
        self.manager.close_all()
        super().closeEvent(event)
        if event.isAccepted():
            QApplication.instance().quit()


LauncherWindow = MainWindow
