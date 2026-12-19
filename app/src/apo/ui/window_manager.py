"""Rejestr okien obrazów, narzędzi i operacji w toku.

Akcje są wiązane z identyfikatorem dokumentu."""

from __future__ import annotations

import math
from collections.abc import Callable
from functools import partial
from pathlib import Path
from uuid import UUID

import numpy as np
from numpy.typing import NDArray
from PySide6.QtCore import QObject, QRect, QSettings, Qt, QThreadPool, QTimer, Signal, Slot
from PySide6.QtWidgets import QApplication, QFileDialog, QMessageBox, QWidget

from apo.algorithms.arithmetic import add_constant, add_images, difference, multiply_constant
from apo.algorithms.components import BinaryComponents
from apo.algorithms.filters import (
    canny,
    kirsch_filter,
    median_filter,
    sharpen_filter,
    smoothing_filter,
    sobel_filter,
)
from apo.algorithms.grabcut import GrabCutRectangle, GrabCutResult, grabcut
from apo.algorithms.histogram import count_histogram
from apo.algorithms.hough import HoughResult
from apo.algorithms.logic import bitwise_not, bitwise_pair, mask_to_8bit, mask_to_binary
from apo.algorithms.object_features import ObjectFeatures
from apo.algorithms.point import (
    apply_mapping,
    equalize_selective,
    negate,
    requantize,
    stretch_linear,
    threshold_binary,
    threshold_inverse_gray,
)
from apo.algorithms.segmentation import threshold_adaptive, threshold_otsu, threshold_range
from apo.algorithms.skeleton import skeletonize
from apo.application.morphology import apply_morphology
from apo.application.object_report import ObjectReport
from apo.application.operation_service import OperationService
from apo.application.ports.image_io import ImageReadError, ImageWriteError
from apo.application.workspace_service import WorkspaceService
from apo.domain.image_document import ImageDocument
from apo.ui.adaptive_threshold_window import AdaptiveThresholdWindow
from apo.ui.channel_histogram_window import ChannelHistogramWindow
from apo.ui.grabcut_window import GrabCutWindow
from apo.ui.histogram_window import HistogramWindow
from apo.ui.hough_window import HoughWindow
from apo.ui.image_window import ImageWindow
from apo.ui.lab2_window import Lab2Window
from apo.ui.lab3_window import Lab3Window
from apo.ui.lut_dialog import LutDialog
from apo.ui.object_features_window import ObjectFeaturesWindow
from apo.ui.operation_worker import (
    HoughJob,
    ImageAlgorithm,
    ImageOperationJob,
    LabeledImageResult,
    ObjectAnalysisJob,
    ObjectMeasurementJob,
)
from apo.ui.operations_window import OperationsWindow
from apo.ui.threshold_range_window import ThresholdRangeWindow


class WindowManager(QObject):
    changed = Signal()
    operation_finished = Signal(str)
    _LAB_MENU_SETTING = "view/lab_menu"

    def __init__(
        self, service: WorkspaceService, owner: QWidget, *, settings: QSettings | None = None
    ) -> None:
        super().__init__(owner)
        self.service = service
        self.owner = owner
        self.images: dict[UUID, ImageWindow] = {}
        self.tools: dict[tuple[UUID, str], QWidget] = {}
        self._settings = settings
        self._lab_menu_enabled = settings is not None and bool(
            settings.value(self._LAB_MENU_SETTING, False, type=bool)
        )
        self._operation_service = OperationService(service.workspace)
        self._workers = QThreadPool(self)
        self._jobs: dict[object, ImageOperationJob] = {}
        self._sync_enabled = False
        self._propagating = False

    @property
    def busy(self) -> bool:
        return bool(self._jobs)

    def open_dialog(self) -> None:
        paths, _ = QFileDialog.getOpenFileNames(
            self.owner, "Otwórz obrazy", "",
            "Obrazy (*.bmp *.tif *.tiff *.png *.jpg *.jpeg);;Wszystkie pliki (*)",
        )
        for filename in paths:
            try:
                self.open_path(Path(filename))
            except ImageReadError as error:
                QMessageBox.warning(self.owner, "Błąd otwierania", f"{filename}\n{error}")

    def open_path(self, path: Path) -> ImageDocument:
        document = self.service.open(path)
        self._add_image(document)
        return document

    def set_lab_menu_enabled(self, enabled: bool) -> None:
        if self._lab_menu_enabled == enabled:
            return
        self._lab_menu_enabled = enabled
        for window in self.images.values():
            window.set_lab_menu_enabled(enabled)
        if self._settings is not None:
            self._settings.setValue(self._LAB_MENU_SETTING, enabled)

    def _add_image(self, document: ImageDocument) -> None:
        doc_id = document.document_id
        callbacks: dict[str, Callable[..., None]] = {
            "open": self.open_dialog,
            "save": lambda *_, key=doc_id: self.save(key),
            "save_as": lambda *_, key=doc_id: self.save_as(key),
            "duplicate": lambda *_, key=doc_id: self.duplicate(key),
            "lut": lambda *_, key=doc_id: self.show_lut(key),
            "histogram": lambda *_, key=doc_id: self.show_histogram(key),
            "operations": lambda *_, key=doc_id: self.show_operations(key),
            "lab2": partial(self.show_lab2, doc_id),
            "lab3": lambda *_, key=doc_id: self.show_lab3(key),
            "lab3_stretch": lambda *_, key=doc_id: self.show_operations(key, manual_stretch=True),
            "threshold_range": lambda *_, key=doc_id: self.show_threshold_range(key),
            "otsu": lambda *_, key=doc_id: self.run_otsu(key),
            "adaptive_threshold": lambda *_, key=doc_id: self.show_adaptive_threshold(key),
            "grabcut": lambda *_, key=doc_id: self.show_grabcut(key),
            "object_features": lambda *_, key=doc_id: self.show_object_features(key),
            "hough": lambda *_, key=doc_id: self.show_hough(key),
            "skeletonize": lambda *_, key=doc_id: self.run_algorithm(
                key, "szkieletyzacja", skeletonize
            ),
            "negate": lambda *_, key=doc_id: self.show_operations(key, "negate"),
            "requantize": lambda *_, key=doc_id: self.show_operations(key, "requantize"),
            "stretch": lambda *_, key=doc_id: self.show_operations(key, "stretch"),
            "equalize": lambda *_, key=doc_id: self.show_operations(key, "equalize"),
        }
        window = ImageWindow(
            document,
            callbacks,
            lab_menu_enabled=self._lab_menu_enabled,
            change_menu_layout=self.set_lab_menu_enabled,
        )
        self.images[doc_id] = window
        window.closed.connect(self._closed_image)
        window.activated.connect(self.activate_context)
        window.view.scale_changed.connect(lambda value, key=doc_id: self._sync_scale(key, value))
        window.view.position_changed.connect(lambda x, y, key=doc_id: self._sync_position(key, x, y))
        window.show()
        QTimer.singleShot(0, window.view.fit)
        self.service.select(doc_id)
        self._refresh_lab2_operands()
        self.changed.emit()

    def activate_context(self, document_id: UUID) -> None:
        if document_id in self.images:
            self.service.select(document_id)
            self.changed.emit()

    def activate(self, document_id: UUID) -> None:
        window = self.images.get(document_id)
        if window is not None:
            if window.isMinimized():
                window.showNormal()
            window.raise_()
            window.activateWindow()
            self.activate_context(document_id)

    def _closed_image(self, document_id: UUID) -> None:
        if document_id not in self.images:
            return
        self.images.pop(document_id, None)
        for key in list(self.tools):
            if key[0] == document_id:
                tool = self.tools.pop(key)
                tool.close()
        self.service.close(document_id)
        self._refresh_lab2_operands()
        self.changed.emit()

    def close_image(self, document_id: UUID) -> None:
        window = self.images.get(document_id)
        if window is not None:
            window.close()

    def close_all(self) -> None:
        for doc_id in list(self.images):
            self.close_image(doc_id)

    def duplicate(self, document_id: UUID) -> None:
        if document_id in self.images:
            self._add_image(self.service.duplicate(document_id))

    def save(self, document_id: UUID) -> None:
        if document_id not in self.images:
            return
        document = self.service.workspace.get(document_id)
        if document.path is None:
            self.save_as(document_id)
        else:
            self._write(document_id, None)

    def save_as(self, document_id: UUID) -> None:
        if document_id not in self.images:
            return
        document = self.service.workspace.get(document_id)
        filters = {
            "PNG (*.png)": ".png",
            "BMP (*.bmp)": ".bmp",
            "JPEG (*.jpg *.jpeg)": ".jpg",
            "TIFF (*.tif *.tiff)": ".tif",
        }
        initial = str(document.path) if document.path else f"{document.name}.png"
        preferred_suffix = Path(initial).suffix.lower()
        default_filter = next(
            (k for k, v in filters.items() if preferred_suffix in (v, ".jpeg" if v == ".jpg" else ".tiff" if v == ".tif" else "")),
            "PNG (*.png)",
        )
        filename, selected = QFileDialog.getSaveFileName(
            self.owner, "Zapisz obraz jako", initial, ";;".join(filters), default_filter,
        )
        if filename:
            path = Path(filename)
            if not path.suffix:
                path = path.with_suffix(filters.get(selected, ".png"))
            self._write(document_id, path)

    def _write(self, document_id: UUID, path: Path | None) -> None:
        try:
            self.service.save(document_id, path)
        except ImageWriteError as error:
            QMessageBox.warning(self.owner, "Błąd zapisu", str(error))
            return
        doc = self.service.workspace.get(document_id)
        self.images[document_id].setWindowTitle(doc.name)
        self._refresh_lab2_operands()
        self.changed.emit()

    def _show_tool(self, document_id: UUID, kind: str, factory: Callable[[], QWidget]) -> QWidget | None:
        if document_id not in self.images:
            return None
        key = (document_id, kind)
        existing = self.tools.get(key)
        if existing is not None:
            existing.show()
            existing.raise_()
            existing.activateWindow()
            return existing
        tool = factory()
        tool.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, True)
        self.tools[key] = tool
        tool.destroyed.connect(lambda *_, k=key: self.tools.pop(k, None))
        tool.show()
        return tool

    def show_histogram(self, document_id: UUID) -> None:
        """Szarości: niezmieniony histogram z progowaniem.

        RGB/RGBA: osobne, niezależne okno dla każdego kanału. Ponowne wywołanie
        aktywuje otwarte okna zamiast tworzyć duplikaty. LUT pozostaje niezależna.
        """
        if document_id not in self.images:
            return
        try:
            doc = self.service.workspace.get(document_id)
            if doc.pixels.ndim == 2:

                def build_gray() -> QWidget:
                    counts = self.service.histogram(document_id)
                    dialog = HistogramWindow(doc, counts)
                    dialog.threshold_requested.connect(self._on_threshold)
                    return dialog

                self._show_tool(document_id, "histogram", build_gray)
                return

            # Histogram uwzględnia kanał alfa, jeśli jest dostępny.
            counts = count_histogram(doc.pixels, include_alpha=True)
            new_windows: list[tuple[int, QWidget]] = []
            for index, name in enumerate(("R", "G", "B", "A")[: counts.shape[1]]):
                kind = f"histogram_{name}"
                was_open = (document_id, kind) in self.tools

                def build_channel(i: int = index) -> QWidget:
                    return ChannelHistogramWindow(doc, counts[:, i], i)

                tool = self._show_tool(document_id, kind, build_channel)
                if tool is not None and not was_open:
                    new_windows.append((index, tool))
            self._position_channel_histograms(document_id, new_windows)
        except ValueError as error:
            QMessageBox.warning(self.owner, "Histogram", str(error))

    def _position_channel_histograms(
        self, document_id: UUID, windows: list[tuple[int, QWidget]]
    ) -> None:
        """Ułóż tylko nowe okna; nigdy nie przestawiaj ręcznie ułożonych."""
        if not windows:
            return
        image_window = self.images.get(document_id)
        if image_window is None:
            return
        screen = (
            QApplication.screenAt(image_window.frameGeometry().center())
            or QApplication.primaryScreen()
        )
        if screen is None:
            return
        area = screen.availableGeometry()
        tile_width = min(465, max(220, (area.width() - 36) // 2))
        tile_height = min(355, max(180, (area.height() - 48) // 2))
        start_x = max(area.left(), area.right() - 2 * tile_width - 12)
        start_y = area.top() + 12
        for index, window in windows:
            column, row = index % 2, index // 2
            window.setGeometry(
                start_x + column * tile_width,
                start_y + row * tile_height,
                tile_width,
                tile_height,
            )

    def show_lut(self, document_id: UUID) -> None:
        def build() -> QWidget:
            doc = self.service.workspace.get(document_id)
            counts = self.service.histogram(document_id)
            dialog = LutDialog(doc, counts)
            dialog.mapping_applied.connect(
                lambda values, key=document_id: self.run_algorithm(
                    key, "LUT przekodowania", lambda pix: apply_mapping(pix, values)
                )
            )
            return dialog
        try:
            self._show_tool(document_id, "lut", build)
        except ValueError as error:
            QMessageBox.warning(self.owner, "LUT", str(error))

    def show_operations(
        self, document_id: UUID, operation: str | None = None, *, manual_stretch: bool = False
    ) -> None:
        def build() -> QWidget:
            doc = self.service.workspace.get(document_id)
            tool = OperationsWindow(doc, manual_stretch=manual_stretch)
            tool.requested.connect(self._on_operation)
            return tool

        kind = "lab3_stretch" if manual_stretch else "operations"
        tool = self._show_tool(document_id, kind, build)
        if not manual_stretch and isinstance(tool, OperationsWindow) and operation is not None:
            index = tool.operation.findData(operation)
            if index >= 0:
                tool.operation.setCurrentIndex(index)

    def _on_operation(self, document_id: UUID, key: str, params: object) -> None:
        if key in ("binary", "inverse"):
            self.show_histogram(document_id)
            return
        if not isinstance(params, dict):
            return
        if key == "negate":
            self.run_algorithm(document_id, "negacja", negate)
        elif key == "requantize":
            level = int(params["levels"])
            self.run_algorithm(document_id, f"kwantyzacja {level} poziomów", lambda pix: requantize(pix, level))
        elif key == "equalize":
            self.run_algorithm(document_id, "equalizacja selektywna", equalize_selective)
        elif key == "stretch":
            lo = None if params["auto"] else int(params["source_min"])
            hi = None if params["auto"] else int(params["source_max"])
            dest_lo, dest_hi = int(params["target_min"]), int(params["target_max"])
            self.run_algorithm(document_id, "rozciąganie liniowe", lambda pix: stretch_linear(pix, lo, hi, dest_lo, dest_hi))

    def _refresh_lab2_operands(self) -> None:
        documents = self.service.workspace.documents
        for tool in self.tools.values():
            if isinstance(tool, Lab2Window):
                tool.refresh_documents(documents)

    def show_lab2(self, document_id: UUID, operation: str | None = None) -> None:
        """Otwórz parametry operacji dla wskazanego obrazu A."""
        if document_id not in self.images:
            return

        def build() -> QWidget:
            source = self.service.workspace.get(document_id)
            tool = Lab2Window(source, self.service.workspace.documents)
            tool.requested.connect(self._on_lab2_request)
            return tool

        tool = self._show_tool(document_id, "lab2", build)
        if isinstance(tool, Lab2Window) and operation is not None:
            tool.select_operation(operation)

    def _on_lab2_request(self, source_id: UUID, key: str, params: object) -> None:
        """Sprawdź operandy i przekaż wybraną operację do kolejki."""
        if not isinstance(params, dict) or source_id not in self.images:
            return
        try:
            base = self.service.workspace.get(source_id).pixels
            if base.ndim != 2 or base.dtype != np.uint8:
                raise ValueError("Wybierz obraz w skali szarości o głębi 8 bitów.")

            def other_image(doc_id: UUID) -> NDArray[np.uint8]:
                doc = self.service.workspace.get(doc_id)
                image = doc.pixels
                if image.dtype != np.uint8 or image.ndim != 2 or image.shape != base.shape:
                    raise ValueError(
                        f"Niezgodny obraz '{doc.name}': wymagany obraz szary uint8 "
                        f"o rozmiarze {base.shape[1]}×{base.shape[0]}."
                    )
                return image.copy()

            label = next(
                (text for text, identifier in Lab2Window.OPERATIONS if identifier == key), key
            )
            sat = bool(params["saturation"])
            constant = int(params["constant"])
            operation: ImageAlgorithm
            if key == "add_images":
                ids = params["others"]
                if not isinstance(ids, list) or not 1 <= len(ids) <= 4 or len(set(ids)) != len(ids):
                    raise ValueError("Wybierz 1-4 różne dodatkowe obrazy.")
                others = [other_image(doc_id) for doc_id in ids]

                def add_operands(pix: NDArray[np.uint8]) -> NDArray[np.uint8]:
                    return add_images([pix, *others], saturation=sat)

                operation = add_operands
            elif key == "add_const":
                operation = partial(add_constant, constant=constant, saturation=sat)
            elif key == "mul_const":
                label = f"Mnożenie ×{constant}" + ("" if sat else " bez wysycenia")
                operation = partial(multiply_constant, constant=constant, saturation=sat)
            elif key in ("diff", "abs_diff", "and", "or", "xor"):
                peer = other_image(params["other"])
                if key == "diff":
                    signed_view = bool(params["signed_view"])
                    reverse = bool(params["reverse"])
                    order = "B - A" if reverse else "A - B"
                    label = f"Różnica {order}" + (" (0 = 128)" if signed_view else "")

                    operation = (
                        partial(difference, peer, signed_view=signed_view)
                        if reverse else partial(difference, second=peer, signed_view=signed_view)
                    )
                elif key == "abs_diff":
                    operation = partial(difference, second=peer, absolute=True)
                else:
                    operation = partial(bitwise_pair, second=peer, operator=key)
            elif key == "not":
                operation = bitwise_not
            elif key == "mask_8":
                operation = mask_to_8bit
            elif key == "mask_bin":
                operation = mask_to_binary
            elif key in ("smooth", "sharpen", "kirsch", "sobel", "median"):
                border, border_value = str(params["border"]), int(params["border_value"])
                kernel = str(params["kernel"])
                variant = next(
                    (caption for caption, name in Lab2Window.FILTER_VARIANTS.get(key, ())
                     if name == kernel),
                    kernel,
                )
                if key == "smooth":
                    weight = int(params["center_weight"])
                    label = f"Wygładzanie - {variant}"
                    if kernel == "weighted":
                        label += f", k={weight}"
                    operation = partial(
                        smoothing_filter, kernel_name=kernel, center_weight=weight,
                        border=border, value=border_value,
                    )
                elif key == "sharpen":
                    label = f"Wyostrzanie - {variant}"
                    operation = partial(
                        sharpen_filter, kernel_name=kernel, border=border, value=border_value
                    )
                elif key == "kirsch":
                    direction = kernel.removeprefix("kirsch_")
                    label = f"Kirsch - kierunek {direction.upper()}"
                    operation = partial(
                        kirsch_filter, direction=direction, border=border, value=border_value
                    )
                elif key == "sobel":
                    label = f"Sobel - {variant}"
                    operation = partial(
                        sobel_filter, variant=kernel, border=border, value=border_value
                    )
                else:
                    size = int(params["median_size"])
                    operation = partial(median_filter, size=size, border=border, value=border_value)
            elif key == "canny":
                low, high = int(params["low"]), int(params["high"])
                operation = partial(canny, threshold_low=low, threshold_high=high)
            else:
                raise ValueError("Wybrana operacja jest niedostępna.")

            self.run_algorithm(source_id, label, operation)
        except (ValueError, KeyError, TypeError) as error:
            QMessageBox.warning(self.owner, "Operacja na obrazie", str(error))

    def show_lab3(self, document_id: UUID) -> None:
        """Otwórz modalne parametry morfologii dla wskazanego okna obrazu."""
        if document_id not in self.images:
            return
        source = self.service.workspace.get(document_id)
        if source.pixels.ndim != 2 or source.pixels.dtype != np.uint8:
            QMessageBox.warning(
                self.owner, "Morfologia", "Wybierz obraz w skali szarości o głębi 8 bitów."
            )
            return

        def build() -> QWidget:
            dialog = Lab3Window(source, self.images[document_id])
            dialog.requested.connect(self._on_lab3_request)
            return dialog

        self._show_tool(document_id, "lab3", build)

    def _on_lab3_request(self, source_id: UUID, operation: str, element: str) -> None:
        if source_id not in self.images:
            return
        operations = {key: label for label, key in Lab3Window.OPERATIONS}
        elements = {key: label for label, key in Lab3Window.ELEMENTS}
        if operation not in operations or element not in elements:
            QMessageBox.warning(
                self.owner, "Morfologia", "Wybierz operację i element strukturalny z listy."
            )
            return
        label = f"{operations[operation]} - {elements[element]}"
        algorithm = partial(apply_morphology, operation=operation, element=element)
        self.run_algorithm(source_id, label, algorithm)

    def _on_threshold(self, document_id: UUID, key: str, threshold: int) -> None:
        if key == "binary":
            self.run_algorithm(document_id, f"progowanie binarne t={threshold}", lambda pix: threshold_binary(pix, threshold))
        elif key == "inverse":
            self.run_algorithm(document_id, f"progowanie odwrotne t={threshold}", lambda pix: threshold_inverse_gray(pix, threshold))

    def show_threshold_range(self, document_id: UUID) -> None:
        if document_id not in self.images:
            return
        document = self.service.workspace.get(document_id)
        if document.pixels.ndim != 2:
            return

        def build() -> QWidget:
            counts = self.service.histogram(document_id)
            dialog = ThresholdRangeWindow(document, counts[:, 0])
            dialog.requested.connect(self._on_threshold_range)
            return dialog

        self._show_tool(document_id, "threshold_range", build)

    def _on_threshold_range(self, document_id: UUID, lower: int, upper: int) -> None:
        label = f"progowanie dwoma progami {lower}-{upper}"
        self.run_algorithm(document_id, label, partial(threshold_range, lower=lower, upper=upper))

    def run_otsu(self, document_id: UUID) -> None:
        def segment(pixels: NDArray[np.uint8]) -> LabeledImageResult:
            threshold, mask = threshold_otsu(pixels)
            return LabeledImageResult(label=f"progowanie Otsu t={threshold}", pixels=mask)

        self.run_algorithm(document_id, "progowanie Otsu", segment)

    def show_adaptive_threshold(self, document_id: UUID) -> None:
        if document_id not in self.images:
            return
        document = self.service.workspace.get(document_id)
        if document.pixels.ndim != 2:
            return

        def build() -> QWidget:
            dialog = AdaptiveThresholdWindow(document)
            dialog.requested.connect(self._on_adaptive_threshold)
            return dialog

        self._show_tool(document_id, "adaptive_threshold", build)

    def _on_adaptive_threshold(
        self, document_id: UUID, method: str, block_size: int, c: float, inverse: bool
    ) -> None:
        method_label = "Gauss" if method == "gaussian" else "średnia"
        polarity = ", odwrócone" if inverse else ""
        label = f"progowanie adaptacyjne - {method_label}, {block_size}x{block_size}, C={c:g}{polarity}"
        algorithm = partial(
            threshold_adaptive, method=method, block_size=block_size, c=c, inverse=inverse
        )
        self.run_algorithm(document_id, label, algorithm)

    def show_grabcut(self, document_id: UUID) -> None:
        if document_id not in self.images:
            return
        document = self.service.workspace.get(document_id)

        def build() -> QWidget:
            dialog = GrabCutWindow(document)
            dialog.requested.connect(self._on_grabcut_request)
            return dialog

        self._show_tool(document_id, "grabcut", build)

    def _on_grabcut_request(
        self,
        document_id: UUID,
        rectangle: GrabCutRectangle | None,
        labels: NDArray[np.uint8] | None,
        iterations: int,
    ) -> None:
        tool = self.tools.get((document_id, "grabcut"))
        if document_id not in self.images or not isinstance(tool, GrabCutWindow):
            return
        document = self.service.workspace.get(document_id)
        algorithm = partial(grabcut, rectangle=rectangle, labels=labels, iterations=iterations)
        label = "GrabCut - prostokąt" if rectangle is not None else "GrabCut - poprawki"
        job = ImageOperationJob(document_id, label, document.pixels, algorithm)
        tool.begin_job(job.token)
        self._start_job(job)

    def show_object_features(self, document_id: UUID) -> None:
        window = self.images.get(document_id)
        if window is None:
            return
        document = self.service.workspace.get(document_id)

        def build() -> QWidget:
            tool = ObjectFeaturesWindow(document)
            tool.requested.connect(self._on_object_features_request)
            tool.measurement_requested.connect(self._on_object_measurement_request)
            tool.export_requested.connect(
                lambda report, path: self._save_object_report(tool, report, path)
            )
            tool.highlight_changed.connect(window.view.set_selection_highlight)
            tool.finished.connect(lambda _result: window.view.set_selection_highlight(None))
            return tool

        self._show_tool(document_id, "object_features", build)

    def _on_object_features_request(self, document_id: UUID, dark_foreground: bool) -> None:
        tool = self.tools.get((document_id, "object_features"))
        if document_id not in self.images or not isinstance(tool, ObjectFeaturesWindow):
            return
        document = self.service.workspace.get(document_id)
        job = ObjectAnalysisJob(document_id, document.pixels, dark_foreground)
        tool.begin_job(job.token)
        self._start_job(job)

    def _finish_object_analysis(
        self, source_id: UUID, token: UUID, result: BinaryComponents | str
    ) -> None:
        tool = self.tools.get((source_id, "object_features"))
        if isinstance(tool, ObjectFeaturesWindow):
            tool.finish_job(token, result)

    def _on_object_measurement_request(self, document_id: UUID, mask: NDArray[np.uint8]) -> None:
        tool = self.tools.get((document_id, "object_features"))
        if document_id not in self.images or not isinstance(tool, ObjectFeaturesWindow):
            return
        job = ObjectMeasurementJob(document_id, mask)
        tool.begin_measurement(job.token)
        self._start_job(job)

    def _finish_object_measurement(
        self, source_id: UUID, token: UUID, result: ObjectFeatures | str
    ) -> None:
        tool = self.tools.get((source_id, "object_features"))
        if isinstance(tool, ObjectFeaturesWindow):
            tool.finish_measurement(token, result)

    def _save_object_report(
        self, tool: ObjectFeaturesWindow, report: ObjectReport, path: Path
    ) -> None:
        try:
            self.service.save_object_report(report, path)
        except OSError as error:
            tool.status.setText(str(error))
        else:
            tool.status.setText(f"Zapisano {path.name}.")

    def show_hough(self, document_id: UUID) -> None:
        if document_id not in self.images:
            return
        document = self.service.workspace.get(document_id)

        def build() -> QWidget:
            dialog = HoughWindow(document)
            dialog.requested.connect(self._on_hough_request)
            return dialog

        self._show_tool(document_id, "hough", build)

    def _on_hough_request(self, document_id: UUID, min_votes: int) -> None:
        tool = self.tools.get((document_id, "hough"))
        if document_id not in self.images or not isinstance(tool, HoughWindow):
            return
        document = self.service.workspace.get(document_id)
        job = HoughJob(document_id, document.pixels, min_votes)
        tool.begin_job(job.token)
        self._start_job(job)

    def _finish_hough(self, source_id: UUID, token: UUID, message: str) -> None:
        tool = self.tools.get((source_id, "hough"))
        if isinstance(tool, HoughWindow):
            tool.finish_job(token, message)

    def run_algorithm(self, source_id: UUID, label: str, algorithm: ImageAlgorithm) -> None:
        if source_id not in self.images:
            return
        document = self.service.workspace.get(source_id)
        if document.pixels.ndim != 2:
            QMessageBox.warning(
                self.owner, "Operacja na obrazie", "Wybierz obraz w skali szarości."
            )
            return
        self._start_job(ImageOperationJob(source_id, label, document.pixels, algorithm))

    def _start_job(self, job: ImageOperationJob) -> None:
        self._jobs[job.token] = job
        job.signals.completed.connect(self._on_completed, Qt.ConnectionType.QueuedConnection)
        job.signals.failed.connect(self._on_failed, Qt.ConnectionType.QueuedConnection)
        self._workers.start(job)
        self.changed.emit()

    @Slot(object)
    def _on_completed(self, info: object) -> None:
        token, source_id, label, pixels = info
        self._jobs.pop(token, None)
        if isinstance(pixels, BinaryComponents):
            self._finish_object_analysis(source_id, token, pixels)
        elif isinstance(pixels, ObjectFeatures):
            self._finish_object_measurement(source_id, token, pixels)
        elif isinstance(pixels, HoughResult):
            if source_id in self.images:
                message = "Brak wykrytych prostych. Zmniejsz minimalną liczbę głosów."
                if pixels.line_count:
                    try:
                        result = self._operation_service.add_result(source_id, label, pixels.pixels)
                        self._add_image(result)
                        message = f"Liczba wykrytych prostych: {pixels.line_count}."
                    except (ValueError, KeyError) as error:
                        message = str(error)
                self._finish_hough(source_id, token, message)
        elif source_id in self.images:
            try:
                if isinstance(pixels, GrabCutResult):
                    tool = self.tools.get((source_id, "grabcut"))
                    if isinstance(tool, GrabCutWindow):
                        tool.finish_job(token, pixels.labels)
                    result = self._operation_service.add_mask_result(source_id, label, pixels.mask)
                else:
                    result = self._operation_service.add_result(source_id, label, pixels)
                self._add_image(result)
            except (ValueError, KeyError) as error:
                QMessageBox.warning(self.owner, "Wynik operacji", str(error))
        self.changed.emit()

    @Slot(object)
    def _on_failed(self, info: object) -> None:
        token, message = info
        job = self._jobs.pop(token, None)
        if isinstance(job, ObjectAnalysisJob):
            self._finish_object_analysis(job.source_id, token, str(message))
            self.changed.emit()
            return
        if isinstance(job, ObjectMeasurementJob):
            self._finish_object_measurement(job.source_id, token, str(message))
            self.changed.emit()
            return
        if isinstance(job, HoughJob):
            self._finish_hough(job.source_id, token, str(message))
            self.changed.emit()
            return
        if job is not None:
            tool = self.tools.get((job.source_id, "grabcut"))
            if isinstance(tool, GrabCutWindow):
                tool.finish_job(token)
        QMessageBox.warning(self.owner, "Błąd operacji", str(message))
        self.changed.emit()

    def set_link_enabled(self, enabled: bool) -> None:
        self._sync_enabled = enabled

    def _sync_scale(self, source_id: UUID, percent: float) -> None:
        if not self._sync_enabled or self._propagating:
            return
        self._propagating = True
        try:
            for doc_id, window in self.images.items():
                if doc_id != source_id:
                    window.view.set_scale(max(1, min(1600, percent)))
        finally:
            self._propagating = False

    def _sync_position(self, source_id: UUID, x: float, y: float) -> None:
        if not self._sync_enabled or self._propagating:
            return
        self._propagating = True
        try:
            for doc_id, window in self.images.items():
                if doc_id != source_id:
                    window.view.set_normalized_position(x, y)
        finally:
            self._propagating = False

    def arrange(self, mode: str) -> None:
        if not self.images:
            return
        screen = self.owner.screen() or QApplication.primaryScreen()
        if screen is None:
            return
        area = screen.availableGeometry()
        windows = list(self.images.values())
        count = len(windows)

        def place_frame(window: ImageWindow, frame: QRect) -> None:
            window.showNormal()
            handle = window.windowHandle()
            if handle is None:
                return
            window.setGeometry(frame.marginsRemoved(handle.frameMargins()))

        if mode == "cascade":
            w = min(area.width(), max(400, round(area.width() * 0.60)))
            h = min(area.height(), max(300, round(area.height() * 0.65)))
            offset_limit = min(250, area.width() - w, area.height() - h)
            for index, window in enumerate(windows):
                offset = (index * 34) % (offset_limit + 1)
                place_frame(window, QRect(area.x() + offset, area.y() + offset, w, h))
                window.raise_()
        else:
            cols = 2 if count == 2 else math.ceil(math.sqrt(count))
            rows = math.ceil(count / cols)
            tile_width, tile_height = area.width() // cols, area.height() // rows
            for index, window in enumerate(windows):
                col, row = index % cols, index // cols
                place_frame(
                    window,
                    QRect(
                        area.x() + col * tile_width, area.y() + row * tile_height,
                        tile_width, tile_height,
                    ),
                )
        self.changed.emit()
