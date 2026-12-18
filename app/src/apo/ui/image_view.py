"""Skalowanie i przesuwanie obrazu bez zmiany jego pikseli (QGraphicsView)."""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QBrush, QColor, QPixmap, QResizeEvent, QWheelEvent
from PySide6.QtWidgets import QGraphicsPixmapItem, QGraphicsScene, QGraphicsView, QWidget

from apo.ui.image_adapter import to_qimage


class ImageView(QGraphicsView):
    """Skala 100% oznacza jeden piksel źródłowy na piksel logiczny widoku.

    Powiększanie dotyczy tylko transformacji sceny, a nie tablicy NumPy.
    """

    scale_changed = Signal(float)
    position_changed = Signal(float, float)

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._scene = QGraphicsScene(self)
        self.setScene(self._scene)
        self._item: QGraphicsPixmapItem | None = None
        self._selection: QGraphicsPixmapItem | None = None
        self._mode = "fit"
        self._percent = 100.0
        self._syncing = False
        self.setBackgroundBrush(QBrush(QColor("#11161d")))
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setDragMode(QGraphicsView.DragMode.ScrollHandDrag)
        self.setTransformationAnchor(QGraphicsView.ViewportAnchor.AnchorUnderMouse)
        self.setResizeAnchor(QGraphicsView.ViewportAnchor.AnchorViewCenter)
        self.horizontalScrollBar().valueChanged.connect(self._emit_position)
        self.verticalScrollBar().valueChanged.connect(self._emit_position)

    @property
    def percent(self) -> float:
        return self._percent

    @property
    def mode(self) -> str:
        return self._mode

    def set_image(self, pixels: NDArray[np.uint8]) -> None:
        pixmap = QPixmap.fromImage(to_qimage(pixels))
        self._scene.clear()
        self._selection = None
        self._item = self._scene.addPixmap(pixmap)
        self._scene.setSceneRect(self._item.boundingRect())
        self._mode = "fit"
        self.fit()

    def set_selection_highlight(self, mask: NDArray[np.uint8] | None) -> None:
        """Pokaż nakładkę dla maski 0/1 albo usuń ją po zakończeniu wyboru."""
        if mask is None:
            if self._selection is not None:
                self._scene.removeItem(self._selection)
                self._selection = None
            return

        rgba = np.empty((*mask.shape, 4), dtype=np.uint8)
        rgba[..., :3] = (32, 164, 242)
        rgba[..., 3] = mask * 160
        pixmap = QPixmap.fromImage(to_qimage(rgba))
        if self._selection is None:
            self._selection = self._scene.addPixmap(pixmap)
            self._selection.setZValue(1)
            self._selection.setAcceptedMouseButtons(Qt.MouseButton.NoButton)
        else:
            self._selection.setPixmap(pixmap)

    def fit(self) -> None:
        if self._item is None:
            return
        self._mode = "fit"
        self.resetTransform()
        self.fitInView(self._item, Qt.AspectRatioMode.KeepAspectRatio)
        self._percent = 100.0 * self.transform().m11()
        self.scale_changed.emit(self._percent)

    def original(self) -> None:
        self.set_scale(100)

    def set_scale(self, percent: int | float) -> None:
        if not 1 <= percent <= 1600:
            raise ValueError("Powiększenie musi być w zakresie 1-1600%.")
        if self._item is None:
            return
        self._mode = "custom"
        self._percent = float(percent)
        self.resetTransform()
        self.scale(self._percent / 100.0, self._percent / 100.0)
        self.scale_changed.emit(self._percent)

    def zoom(self, factor: float) -> None:
        self.set_scale(max(1.0, min(1600.0, self._percent * factor)))

    def resizeEvent(self, event: QResizeEvent) -> None:
        super().resizeEvent(event)
        if self._mode == "fit":
            self.fit()

    def wheelEvent(self, event: QWheelEvent) -> None:
        if self._item is not None and event.modifiers() & Qt.KeyboardModifier.ControlModifier:
            delta = event.angleDelta().y()
            if delta:
                self.zoom(1.15 if delta > 0 else 1 / 1.15)
            event.accept()
        else:
            super().wheelEvent(event)

    def normalized_position(self) -> tuple[float, float]:
        rect = self.sceneRect()
        center = self.mapToScene(self.viewport().rect().center())
        if rect.width() <= 0 or rect.height() <= 0:
            return 0.5, 0.5
        return (
            max(0.0, min(1.0, (center.x() - rect.left()) / rect.width())),
            max(0.0, min(1.0, (center.y() - rect.top()) / rect.height())),
        )

    def set_normalized_position(self, x: float, y: float) -> None:
        rect = self.sceneRect()
        if rect.width() > 0 and rect.height() > 0:
            self._syncing = True
            try:
                self.centerOn(rect.left() + x * rect.width(), rect.top() + y * rect.height())
            finally:
                self._syncing = False

    def _emit_position(self, unused: int) -> None:
        del unused
        if not self._syncing and self._item is not None:
            self.position_changed.emit(*self.normalized_position())
