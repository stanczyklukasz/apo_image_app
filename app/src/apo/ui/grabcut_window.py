"""Narzędzie do zaznaczania prostokąta i poprawek GrabCut."""

from uuid import UUID

import numpy as np
from numpy.typing import NDArray
from PySide6.QtCore import QPoint, QPointF, QRectF, Qt, Signal
from PySide6.QtGui import (
    QBrush,
    QColor,
    QImage,
    QMouseEvent,
    QPainter,
    QPainterPath,
    QPainterPathStroker,
    QPen,
)
from PySide6.QtWidgets import (
    QButtonGroup,
    QDialog,
    QGraphicsPathItem,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
)

from apo.algorithms.grabcut import GrabCutLabel, GrabCutRectangle, validate_grabcut_rectangle
from apo.domain.image_document import ImageDocument
from apo.ui.image_view import ImageView


class GrabCutView(ImageView):
    rectangle_changed = Signal()

    def __init__(self, document: ImageDocument) -> None:
        super().__init__()
        self.set_image(document.pixels)
        self.setDragMode(ImageView.DragMode.NoDrag)
        self.setToolTip("Ctrl + rolka zmienia powiększenie obrazu.")
        self.rectangle: GrabCutRectangle | None = None
        self.label: GrabCutLabel | None = None
        self._origin: QPoint | None = None
        self._strokes: list[tuple[GrabCutLabel, QGraphicsPathItem]] = []
        self._active_stroke: QGraphicsPathItem | None = None
        self._centerline = QPainterPath()
        self._stroker = QPainterPathStroker()
        self._stroker.setWidth(5)
        self._stroker.setCapStyle(Qt.PenCapStyle.RoundCap)
        self._stroker.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
        pen = QPen(QColor("#ffd166"), 2)
        pen.setCosmetic(True)
        self._outline = self.scene().addRect(QRectF(), pen)
        self._outline.setZValue(1)
        self._outline.hide()

    def clear_strokes(self) -> None:
        self._active_stroke = None
        for _, item in self._strokes:
            self.scene().removeItem(item)
        self._strokes.clear()

    def clear_selection(self) -> None:
        self._origin = None
        self.clear_strokes()
        self.rectangle = None
        self._outline.hide()
        self.rectangle_changed.emit()

    def annotated_labels(self, labels: NDArray[np.uint8]) -> NDArray[np.uint8]:
        if not self._strokes:
            return labels
        height, width = labels.shape
        image = QImage(width, height, QImage.Format.Format_Grayscale8)
        samples = np.frombuffer(image.bits(), np.uint8).reshape(height, image.bytesPerLine())
        samples[:, :width] = labels
        painter = QPainter(image)
        try:
            for label, item in self._strokes:
                painter.fillPath(item.path(), QColor(label, label, label))
        finally:
            painter.end()
        return samples[:, :width].copy()

    def mousePressEvent(self, event: QMouseEvent) -> None:
        scene_point = self.mapToScene(event.position().toPoint())
        if event.button() != Qt.MouseButton.LeftButton or not self.sceneRect().contains(
            scene_point
        ):
            super().mousePressEvent(event)
            return
        self._origin = self._pixel(event)
        if self.label is None:
            self._outline.show()
        else:
            point = QPointF(self._origin) + QPointF(0.5, 0.5)
            self._centerline = QPainterPath(point)
            path = QPainterPath()
            radius = self._stroker.width() / 2
            path.addEllipse(point, radius, radius)
            color = "#53e69d" if self.label == GrabCutLabel.FOREGROUND else "#ff6d7f"
            item = self.scene().addPath(path, QPen(Qt.PenStyle.NoPen), QBrush(QColor(color)))
            item.setZValue(2)
            self._strokes.append((self.label, item))
            self._active_stroke = item
        self._draw_to(self._origin)
        event.accept()

    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        if self._origin is None:
            super().mouseMoveEvent(event)
            return
        self._draw_to(self._pixel(event))
        event.accept()

    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        if self._origin is None or event.button() != Qt.MouseButton.LeftButton:
            super().mouseReleaseEvent(event)
            return
        self._draw_to(self._pixel(event))
        self._origin = None
        if self._active_stroke is None:
            self.clear_strokes()
            rect = self._outline.rect()
            self.rectangle = (int(rect.x()), int(rect.y()), int(rect.width()), int(rect.height()))
            self.rectangle_changed.emit()
        else:
            self._active_stroke = None
        event.accept()

    def _pixel(self, event: QMouseEvent) -> QPoint:
        point = self.mapToScene(event.position().toPoint())
        bounds = self.sceneRect()
        return QPoint(
            max(0, min(int(bounds.width()) - 1, int(point.x()))),
            max(0, min(int(bounds.height()) - 1, int(point.y()))),
        )

    def _draw_to(self, point: QPoint) -> None:
        assert self._origin is not None
        if self._active_stroke is None:
            x1, y1 = self._origin.x(), self._origin.y()
            x2, y2 = point.x(), point.y()
            self._outline.setRect(
                QRectF(min(x1, x2), min(y1, y2), abs(x2 - x1) + 1, abs(y2 - y1) + 1)
            )
        else:
            center = QPointF(point) + QPointF(0.5, 0.5)
            if center != self._centerline.currentPosition():
                self._centerline.lineTo(center)
                self._active_stroke.setPath(self._stroker.createStroke(self._centerline))


class GrabCutWindow(QDialog):
    requested = Signal(object, object, object, int)

    def __init__(self, document: ImageDocument) -> None:
        super().__init__(None)
        self.document_id = document.document_id
        self._width, self._height = document.width, document.height
        self._labels: NDArray[np.uint8] | None = None
        self._job: UUID | None = None
        self.setWindowTitle(f"Segmentacja GrabCut - {document.name}")
        self.resize(760, 580)

        layout = QVBoxLayout(self)
        self.canvas = GrabCutView(document)
        tools = QHBoxLayout()
        self._modes = QButtonGroup(self)
        self.rectangle_button = QPushButton("Prostokąt")
        self.foreground_button = QPushButton("Obiekt (zielony)")
        self.background_button = QPushButton("Tło (czerwone)")
        for button, label in (
            (self.rectangle_button, None),
            (self.foreground_button, GrabCutLabel.FOREGROUND),
            (self.background_button, GrabCutLabel.BACKGROUND),
        ):
            button.setCheckable(True)
            self._modes.addButton(button)
            button.clicked.connect(lambda _checked, mode=label: setattr(self.canvas, "label", mode))
            tools.addWidget(button)
        self.rectangle_button.setChecked(True)
        self.clear = QPushButton("Wyczyść")
        self.clear.clicked.connect(self.canvas.clear_selection)
        tools.addWidget(self.clear)
        fit = QPushButton("Dopasuj")
        fit.clicked.connect(self.canvas.fit)
        tools.addWidget(fit)
        tools.addStretch()
        layout.addLayout(tools)
        layout.addWidget(self.canvas, 1)

        self.message = QLabel()
        self.message.setWordWrap(True)
        layout.addWidget(self.message)
        footer = QHBoxLayout()
        self.iterations = QSpinBox()
        self.iterations.setRange(1, 20)
        self.iterations.setValue(5)
        iterations_label = QLabel("&Iteracje")
        iterations_label.setBuddy(self.iterations)
        footer.addWidget(iterations_label)
        footer.addWidget(self.iterations)
        footer.addStretch()
        self.apply = QPushButton("Wykonaj - nowy obraz")
        self.apply.clicked.connect(self._submit)
        footer.addWidget(self.apply)
        close = QPushButton("Zamknij")
        close.clicked.connect(self.close)
        footer.addWidget(close)
        layout.addLayout(footer)

        self.canvas.rectangle_changed.connect(self._on_rectangle_changed)
        self._refresh()

    def begin_job(self, token: UUID) -> None:
        self._job = token
        self._refresh()

    def finish_job(self, token: UUID, labels: NDArray[np.uint8] | None = None) -> None:
        if self._job != token:
            return
        self._job = None
        first_result = self._labels is None
        if labels is not None:
            self._labels = labels
            self.canvas.clear_strokes()
        self._refresh()
        if first_result and labels is not None:
            self.foreground_button.click()

    def _on_rectangle_changed(self) -> None:
        self._labels = None
        self.rectangle_button.click()
        self._refresh()

    def _refresh(self) -> None:
        editing = self._job is None
        self.rectangle_button.setEnabled(editing)
        self.foreground_button.setEnabled(editing and self._labels is not None)
        self.background_button.setEnabled(editing and self._labels is not None)
        self.clear.setEnabled(editing)
        self.canvas.setEnabled(editing)
        self.iterations.setEnabled(editing)
        self.apply.setEnabled(False)
        if not editing:
            self.message.setText("Obliczanie maski…")
            return
        rectangle = self.canvas.rectangle
        if rectangle is None:
            self.message.setText("Zaznacz prostokąt wokół obiektu. Zostaw tło na zewnątrz.")
            return
        try:
            validate_grabcut_rectangle(rectangle, self._width, self._height)
        except ValueError as error:
            self.message.setText(str(error))
            return
        self.apply.setEnabled(True)
        if self._labels is None:
            self.message.clear()
        else:
            self.message.setText("Zaznacz poprawki obiektu lub tła i wykonaj ponownie.")

    def _submit(self) -> None:
        if self._labels is None:
            rectangle, labels = self.canvas.rectangle, None
        else:
            rectangle, labels = None, self.canvas.annotated_labels(self._labels)
        self.requested.emit(self.document_id, rectangle, labels, self.iterations.value())
