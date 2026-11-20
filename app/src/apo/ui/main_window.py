"""Main window with file selection and document presentation."""

from pathlib import Path
from uuid import UUID

from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import QFileDialog, QMainWindow, QMdiArea, QMdiSubWindow, QMessageBox

from apo.application.ports.image_io import ImageReadError, ImageWriteError
from apo.application.workspace_service import WorkspaceService
from apo.domain.image_document import ImageDocument
from apo.ui.document_window import DocumentWindow
from apo.ui.image_view import ImageView
from apo.ui.lut_dialog import LutDialog


class MainWindow(QMainWindow):
    def __init__(self, service: WorkspaceService) -> None:
        super().__init__()
        self._service = service
        self._windows: dict[UUID, DocumentWindow] = {}
        self.setWindowTitle("APO")
        self.resize(1000, 700)

        self._mdi = QMdiArea(self)
        self._mdi.subWindowActivated.connect(self._active_changed)
        self.setCentralWidget(self._mdi)
        self._create_menus()
        self._update_state()

    def _create_menus(self) -> None:
        file_menu = self.menuBar().addMenu("Plik")
        open_action = QAction("Otwórz…", self)
        open_action.setShortcut(QKeySequence.StandardKey.Open)
        open_action.triggered.connect(self._choose_images)
        file_menu.addAction(open_action)

        self._save_action = QAction("Zapisz", self)
        self._save_action.setShortcut(QKeySequence.StandardKey.Save)
        self._save_action.triggered.connect(self._save_active)
        file_menu.addAction(self._save_action)
        self._save_as_action = QAction("Zapisz jako…", self)
        self._save_as_action.setShortcut(QKeySequence.StandardKey.SaveAs)
        self._save_as_action.triggered.connect(self._save_active_as)
        file_menu.addAction(self._save_as_action)
        self._close_action = QAction("Zamknij obraz", self)
        self._close_action.setShortcut(QKeySequence.StandardKey.Close)
        self._close_action.triggered.connect(self._close_active)
        file_menu.addAction(self._close_action)
        file_menu.addSeparator()
        exit_action = QAction("Zakończ", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        image_menu = self.menuBar().addMenu("Obraz")
        self._duplicate_action = QAction("Duplikuj", self)
        self._duplicate_action.setShortcut(QKeySequence("Ctrl+D"))
        self._duplicate_action.triggered.connect(self._duplicate_active)
        image_menu.addAction(self._duplicate_action)

        self._lut_action = QAction("Wyświetl tablicę LUT…", self)
        self._lut_action.setShortcut(QKeySequence("Ctrl+L"))
        self._lut_action.triggered.connect(self._show_lut)
        image_menu.addAction(self._lut_action)

        # window_menu = self.menuBar().addMenu("Okno")
        # self._tile_action = QAction("Obok siebie", self)
        # self._tile_action.triggered.connect(self._mdi.tileSubWindows)
        # window_menu.addAction(self._tile_action)
        # self._cascade_action = QAction("Kaskadowo", self)
        # self._cascade_action.triggered.connect(self._mdi.cascadeSubWindows)
        # window_menu.addAction(self._cascade_action)

        about_action = QAction("O programie", self)
        about_action.triggered.connect(self._show_about)
        self.menuBar().addAction(about_action)

    @property
    def document(self) -> ImageDocument | None:
        return self._service.workspace.active_document

    def _update_state(self) -> None:
        document = self.document
        for action in (
            self._save_action,
            self._save_as_action,
            self._duplicate_action,
            self._close_action,
            self._lut_action,
        ):
            action.setEnabled(document is not None)
        # self._tile_action.setEnabled(has_documents)
        # self._cascade_action.setEnabled(has_documents)
        self.setWindowTitle(f"APO — {document.name}" if document is not None else "APO")
        self.statusBar().showMessage(
            f"{document.width} × {document.height} px" if document is not None else ""
        )

    def _active_changed(self, window: QMdiSubWindow | None) -> None:
        document_id = (
            window.document_id
            if isinstance(window, DocumentWindow) and window.document_id in self._windows
            else None
        )
        self._service.select(document_id)
        self._update_state()

    def _add_document(self, document: ImageDocument) -> None:
        view = ImageView()
        view.set_image(document.pixels)
        window = DocumentWindow(document.document_id, view)
        window.setWindowTitle(document.name)
        window.closed.connect(self._document_closed)
        self._windows[document.document_id] = window
        self._mdi.addSubWindow(window)
        window.show()
        self._mdi.setActiveSubWindow(window)
        self._update_state()

    def _document_closed(self, document_id: UUID) -> None:
        if document_id not in self._windows:
            return
        del self._windows[document_id]
        self._service.close(document_id)
        document = self.document
        if document is not None:
            self._mdi.setActiveSubWindow(self._windows[document.document_id])
        self._update_state()

    def _close_active(self) -> None:
        document = self.document
        if document is not None:
            self._windows[document.document_id].close()

    def _duplicate_active(self) -> None:
        document = self.document
        if document is not None:
            self._add_document(self._service.duplicate(document.document_id))

    def _show_lut(self) -> None:
        document = self.document
        if document is None:
            return
        try:
            counts = self._service.histogram(document.document_id)
        except ValueError as error:
            QMessageBox.warning(self, "Nie można wyświetlić tablicy LUT", str(error))
            return
        dialog = LutDialog(document, counts, self)
        dialog.exec()
        dialog.deleteLater()

    def _write_document(self, document: ImageDocument, path: Path | None = None) -> None:
        try:
            self._service.save(document.document_id, path)
        except ImageWriteError as error:
            QMessageBox.warning(self, "Nie można zapisać obrazu", str(error))
            return
        self._windows[document.document_id].setWindowTitle(document.name)
        self._update_state()
        self.statusBar().showMessage(f"Zapisano: {document.name}")

    def _save_active(self) -> None:
        document = self.document
        if document is None:
            return
        if document.path is None:
            self._save_active_as()
        else:
            self._write_document(document)

    def _save_active_as(self) -> None:
        document = self.document
        if document is None:
            return
        filters = {
            "PNG (*.png)": ".png",
            "BMP (*.bmp)": ".bmp",
            "JPEG (*.jpg *.jpeg)": ".jpg",
            "TIFF (*.tif *.tiff)": ".tif",
        }
        default_name = str(document.path) if document.path is not None else f"{document.name}.png"
        current_suffix = Path(default_name).suffix.lower()
        preferred_suffix = {".jpeg": ".jpg", ".tiff": ".tif"}.get(current_suffix, current_suffix)
        preferred_filter = next(
            (name for name, suffix in filters.items() if preferred_suffix == suffix),
            "PNG (*.png)",
        )
        filename, selected_filter = QFileDialog.getSaveFileName(
            self, "Zapisz obraz jako", default_name, ";;".join(filters), preferred_filter
        )
        if not filename:
            return
        path = Path(filename)
        if not path.suffix:
            path = path.with_suffix(filters.get(selected_filter, ".png"))
        self._write_document(document, path)

    def _show_about(self) -> None:
        QMessageBox.about(
            self,
            "O programie",
            "Aplikacja została wykonana w ramach zajęć APO (Algorytmy Przetwarzania Obrazów) "
            "w semestrze zimowym 2026-2027 na Akademia WIT\n"
            "Prowadząca: dr hab. Korzyńska Anna\n"
            "Autorem kodu aplikacji jest: Łukasz Stańczyk (nr. indeksu: 17821)",
        )

    def _choose_images(self) -> None:
        filenames, _ = QFileDialog.getOpenFileNames(
            self,
            "Otwórz obraz",
            "",
            "Obrazy (*.png *.bmp *.jpg *.jpeg *.tif *.tiff);;Wszystkie pliki (*)",
        )
        for filename in filenames:
            try:
                document = self._service.open(Path(filename))
            except ImageReadError as error:
                QMessageBox.warning(self, "Nie można otworzyć obrazu", str(error))
                continue
            self._add_document(document)
