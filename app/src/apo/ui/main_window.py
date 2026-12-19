"""Minimalny launcher APO: otwieranie i aktywacja obrazów oraz układanie okien."""

from __future__ import annotations

from uuid import UUID

from PySide6.QtCore import QSettings, Qt
from PySide6.QtGui import QAction, QCloseEvent, QKeySequence
from PySide6.QtWidgets import (
    QApplication, QLabel, QListWidget, QListWidgetItem, QMainWindow, QMessageBox,
    QPushButton, QVBoxLayout, QWidget,
)

from apo.application.workspace_service import WorkspaceService
from apo.ui.window_manager import WindowManager


class MainWindow(QMainWindow):
    """Niewielkie centrum sterowania, bez powielania funkcji okna obrazu."""

    def __init__(self, service: WorkspaceService, *, settings: QSettings | None = None) -> None:
        super().__init__()
        self._service = service
        self.manager = WindowManager(service, self, settings=settings)
        self.setWindowTitle("APO - centrum sterowania")
        self.resize(410, 330)
        self.setMinimumSize(350, 260)
        self._build_ui()
        self._build_menus()
        self.manager.changed.connect(self._refresh)
        self._refresh()

    def _build_ui(self) -> None:
        center = QWidget(self)
        layout = QVBoxLayout(center)
        self.open_button = QPushButton("Otwórz obrazy…")
        self.open_button.clicked.connect(self.manager.open_dialog)
        layout.addWidget(self.open_button)
        layout.addWidget(QLabel("Otwarte obrazy:"))
        self.documents = QListWidget(self)
        self.documents.setAlternatingRowColors(True)
        self.documents.setToolTip("Kliknij dwukrotnie, aby aktywować okno obrazu")
        self.documents.currentItemChanged.connect(self._selection_changed)
        self.documents.itemDoubleClicked.connect(lambda _item: self._activate_selected())
        layout.addWidget(self.documents)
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
        self._action(file_menu, "Otwórz obrazy…", "Ctrl+O", self.manager.open_dialog)
        self._action(file_menu, "Zakończ", None, self.close)
        windows_menu = self.menuBar().addMenu("Okna")
        self.activate_action = self._action(
            windows_menu, "Aktywuj wybrany obraz", None, self._activate_selected
        )
        self._action(
            windows_menu, "Ułóż obok siebie / siatka", None,
            lambda: self.manager.arrange("tile"),
        )
        self._action(windows_menu, "Ułóż kaskadowo", None, lambda: self.manager.arrange("cascade"))
        windows_menu.addSeparator()
        self.link_zoom_action = QAction("Synchronizuj powiększenie i przesuwanie", self)
        self.link_zoom_action.setCheckable(True)
        self.link_zoom_action.setChecked(False)
        self.link_zoom_action.toggled.connect(self.manager.set_link_enabled)
        windows_menu.addAction(self.link_zoom_action)
        windows_menu.addSeparator()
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
        self.activate_action.setEnabled(self.selected_id() is not None)

    def _refresh(self) -> None:
        active = self._service.workspace.active_document
        selected_id = active.document_id if active is not None else None
        self.documents.blockSignals(True)
        try:
            self.documents.clear()
            for doc in self._service.workspace.documents:
                if doc.pixels.ndim == 2:
                    channel = "Szarości"
                elif doc.pixels.shape[2] == 3:
                    channel = "RGB"
                else:
                    channel = "RGBA"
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
            f"Otwarte obrazy: {count}  •  "
            + ("Trwa obliczanie…" if self.manager.busy else "Gotowy")
        )

    def _activate_selected(self) -> None:
        doc_id = self.selected_id()
        if doc_id is not None:
            self.manager.activate(doc_id)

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
            QMessageBox.information(
                self, "Trwają obliczenia",
                "Zaczekaj na zakończenie operacji przed zamknięciem aplikacji.",
            )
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
