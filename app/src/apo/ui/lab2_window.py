"""Niemodalne narzędzie LAB 2 powiązane z jednym obrazem źródłowym.

Dla operacji wieloargumentowych pokazuje wszystkie otwarte obrazy jako operandy,
a maski z wykładu prezentuje dokładnie w postaci macierzy 3x3.
"""

from __future__ import annotations

from collections.abc import Sequence
from uuid import UUID

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QMessageBox,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from apo.algorithms.filters import KERNELS, get_kernel
from apo.domain.image_document import ImageDocument


class Lab2Window(QDialog):
    refresh_requested = Signal()
    requested = Signal(object, str, object)  # source document UUID, operator key, params

    OPERATIONS = (
        ("Arytmetyka — dodaj 2–5 obrazów", "add_images"),
        ("Arytmetyka — dodaj liczbę całkowitą", "add_const"),
        ("Arytmetyka — pomnóż przez liczbę całkowitą", "mul_const"),
        ("Arytmetyka — różnica A − B", "diff"),
        ("Arytmetyka — różnica bezwzględna |A − B|", "abs_diff"),
        ("Logika — NOT", "not"),
        ("Logika — AND", "and"),
        ("Logika — OR", "or"),
        ("Logika — XOR", "xor"),
        ("Maska binarna 0/1 → maska 8-bit 0/255", "mask_8"),
        ("Maska 8-bit 0/255 → maska binarna 0/1", "mask_bin"),
        ("Konwolucja — wybierz maskę", "filter"),
        ("Sobel — moduł gradientu Gx/Gy", "sobel_gradient"),
        ("Mediana — wybierz rozmiar", "median"),
        ("Canny — detekcja krawędzi", "canny"),
    )

    KERNEL_LABELS = {
        "mean": "Wygładzanie — uśredniający 3×3",
        "weighted": "Wygładzanie — uśredniający z wagą 2 w środku",
        "gaussian": "Wygładzanie — Gauss 3×3",
        "laplace4": "Laplasjan — 4-sąsiedztwo",
        "laplace8": "Laplasjan — 8-sąsiedztwo",
        "laplace_sharp": "Wyostrzanie — Laplasjan z dodanym obrazem (5 w środku)",
        "sobel_x": "Sobel — maska Gx",
        "sobel_y": "Sobel — maska Gy",
        **{key: "Kirsch — kierunek " + key.split("_")[1].upper() for key in KERNELS if key.startswith("kirsch_")},
    }

    def __init__(self, source: ImageDocument, documents: Sequence[ImageDocument]) -> None:
        super().__init__(None)
        self.document_id: UUID = source.document_id
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, True)
        self.setWindowTitle(f"LAB 2 — operacje na obrazach — {source.name}")
        self.resize(590, 620)
        self.setMinimumWidth(480)
        self._build(source, documents)
        self._refresh()

    def _build(self, source: ImageDocument, documents: Sequence[ImageDocument]) -> None:
        layout = QVBoxLayout(self)
        self.source_text = QLabel(
            f"Obraz A: {source.name} ({source.width} × {source.height}, uint8). "
            "Wyniki tworzą osobne okna."
        )
        self.source_text.setWordWrap(True)
        layout.addWidget(self.source_text)
        self.operation = QComboBox()
        for label, key in self.OPERATIONS:
            self.operation.addItem(label, key)
        layout.addWidget(self.operation)

        self.multi_box = QWidget()
        multi_layout = QVBoxLayout(self.multi_box)
        multi_layout.setContentsMargins(0, 0, 0, 0)
        multi_layout.addWidget(QLabel("Dodawanie: A + wybierz od 1 do 4 innych obrazów (łącznie 2–5):"))
        self.others = QListWidget()
        self.others.setSelectionMode(QListWidget.SelectionMode.MultiSelection)
        self.others.setMaximumHeight(122)
        multi_layout.addWidget(self.others)
        layout.addWidget(self.multi_box)

        self.peer_box = QWidget()
        peer_layout = QFormLayout(self.peer_box)
        peer_layout.setContentsMargins(0, 0, 0, 0)
        self.peer = QComboBox()
        peer_layout.addRow("Obraz B:", self.peer)
        layout.addWidget(self.peer_box)

        self.refresh_documents(documents)
        refresh = QPushButton("Odśwież listę otwartych obrazów")
        refresh.clicked.connect(lambda *args: self.refresh_requested.emit())
        layout.addWidget(refresh)

        self.scalar_box = QWidget()
        scalar_layout = QFormLayout(self.scalar_box)
        scalar_layout.setContentsMargins(0, 0, 0, 0)
        self.constant = QSpinBox()
        self.constant.setRange(-1000, 1000)
        self.constant.setValue(2)
        scalar_layout.addRow("Liczba całkowita:", self.constant)
        layout.addWidget(self.scalar_box)

        self.saturation = QCheckBox("Wysycenie: obetnij wynik do zakresu 0–255")
        self.saturation.setChecked(True)
        self.saturation.setToolTip(
            "Bez wysycenia: wartości wejściowe zostają zawężone przed wykonaniem działania, "
            "zgodnie z LAB 2, zadanie 1."
        )
        layout.addWidget(self.saturation)

        self.kernel_box = QWidget()
        kernel_layout = QVBoxLayout(self.kernel_box)
        kernel_layout.setContentsMargins(0, 0, 0, 0)
        self.kernel = QComboBox()
        for key in KERNELS:
            self.kernel.addItem(self.KERNEL_LABELS.get(key, key), key)
        kernel_layout.addWidget(self.kernel)
        self.kernel_preview = QLabel()
        self.kernel_preview.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.kernel_preview.setStyleSheet("font-family: Consolas, monospace; padding: 6px;")
        kernel_layout.addWidget(self.kernel_preview)
        layout.addWidget(self.kernel_box)

        self.border_box = QWidget()
        border_layout = QFormLayout(self.border_box)
        border_layout.setContentsMargins(0, 0, 0, 0)
        self.border = QComboBox()
        self.border.addItem("Ramka WEJŚCIA: stała n (BORDER_CONSTANT)", "constant_input")
        self.border.addItem("Brzeg WYNIKU: stała n", "constant_output")
        self.border.addItem("Odbicie ramki (BORDER_REFLECT)", "reflect")
        self.border.setCurrentIndex(2)
        self.border_value = QSpinBox()
        self.border_value.setRange(0, 255)
        border_layout.addRow("Brzegi:", self.border)
        border_layout.addRow("Wartość n:", self.border_value)
        layout.addWidget(self.border_box)

        self.median_box = QWidget()
        median_layout = QFormLayout(self.median_box)
        median_layout.setContentsMargins(0, 0, 0, 0)
        self.median_size = QComboBox()
        for size in (3, 5, 7, 9):
            self.median_size.addItem(f"{size} × {size}", size)
        median_layout.addRow("Okno mediany:", self.median_size)
        layout.addWidget(self.median_box)

        self.canny_box = QWidget()
        canny_layout = QFormLayout(self.canny_box)
        canny_layout.setContentsMargins(0, 0, 0, 0)
        self.canny_low = QSpinBox()
        self.canny_high = QSpinBox()
        for ctrl in (self.canny_low, self.canny_high):
            ctrl.setRange(0, 255)
        self.canny_low.setValue(50)
        self.canny_high.setValue(150)
        canny_layout.addRow("Próg niski:", self.canny_low)
        canny_layout.addRow("Próg wysoki:", self.canny_high)
        layout.addWidget(self.canny_box)

        self.help = QLabel()
        self.help.setWordWrap(True)
        layout.addWidget(self.help)
        actions = QHBoxLayout()
        self.apply = QPushButton("Wykonaj → nowy obraz")
        self.apply.clicked.connect(self._emit)
        actions.addWidget(self.apply)
        close = QPushButton("Zamknij")
        close.clicked.connect(self.close)
        actions.addWidget(close)
        layout.addLayout(actions)
        self.operation.currentIndexChanged.connect(self._refresh)
        self.kernel.currentIndexChanged.connect(self._update_kernel_preview)
        self.border.currentIndexChanged.connect(self._refresh_border_value)
        self._update_kernel_preview()

    def refresh_documents(self, documents: Sequence[ImageDocument]) -> None:
        """Przeładuj operandy po otwarciu kolejnych obrazów (bez utraty wyboru)."""
        selected = {
            item.data(Qt.ItemDataRole.UserRole) for item in self.others.selectedItems()
        }
        peer_id = self.peer.currentData()
        self.others.clear()
        self.peer.clear()
        for doc in documents:
            if doc.document_id == self.document_id:
                continue
            caption = f"{doc.name} — {doc.width} × {doc.height}"
            if doc.pixels.ndim != 2:
                caption += " (RGB/RGBA: niezgodny)"
            item = QListWidgetItem(caption)
            item.setData(Qt.ItemDataRole.UserRole, doc.document_id)
            self.others.addItem(item)
            if doc.document_id in selected:
                item.setSelected(True)
            self.peer.addItem(caption, doc.document_id)
            if doc.document_id == peer_id:
                self.peer.setCurrentIndex(self.peer.count() - 1)

    def _refresh_border_value(self, *args: object) -> None:
        del args
        self.border_value.setEnabled(self.border.currentData() != "reflect")

    def _update_kernel_preview(self, *args: object) -> None:
        del args
        matrix = get_kernel(str(self.kernel.currentData()))
        rendered = []
        for row in matrix:
            rendered.append("  ".join(f"{v:6.3g}" for v in row))
        self.kernel_preview.setText("Maska / kernel 3×3:\n" + "\n".join(rendered))

    def _refresh(self, *args: object) -> None:
        del args
        key = str(self.operation.currentData())
        self.multi_box.setVisible(key == "add_images")
        self.peer_box.setVisible(key in ("diff", "abs_diff", "and", "or", "xor"))
        self.scalar_box.setVisible(key in ("add_const", "mul_const"))
        self.saturation.setVisible(key in ("add_images", "add_const", "mul_const"))
        self.kernel_box.setVisible(key == "filter")
        self.border_box.setVisible(key in ("filter", "sobel_gradient", "median"))
        self.median_box.setVisible(key == "median")
        self.canny_box.setVisible(key == "canny")
        self._refresh_border_value()
        if key in ("add_images", "add_const", "mul_const"):
            self.help.setText(
                "LAB 2 z1: działania liczone własnym algorytmem, bez OpenCV. "
                "Tryb bez wysycenia uprzednio zawęża wartości operandów."
            )
        elif key in ("diff", "abs_diff"):
            self.help.setText("LAB 2 z1: ujemna różnica A−B jest obcinana do zera; |A−B| bierze moduł.")
        elif key in ("filter", "sobel_gradient", "median"):
            self.help.setText("LAB 2 z3/z4: OpenCV dozwolone przez PDF. Zawsze wybierz strategię brzegową.")
        elif key == "canny":
            self.help.setText("LAB 2 z5: Canny z parametrami progów; procedura cv2.Canny dopuszczona.")
        elif key.startswith("mask_"):
            self.help.setText("Konwersja maski: wyłącznie 0/1 ↔ 0/255. Wartości spoza domeny są błędem.")
        else:
            self.help.setText("LAB 2 z2: operacje na odpowiadających sobie bitach pikseli.")

    def _emit(self) -> None:
        key = str(self.operation.currentData())
        params: dict[str, object] = {
            "constant": self.constant.value(),
            "saturation": self.saturation.isChecked(),
            "kernel": self.kernel.currentData(),
            "border": self.border.currentData(),
            "border_value": self.border_value.value(),
            "median_size": self.median_size.currentData(),
            "low": self.canny_low.value(),
            "high": self.canny_high.value(),
        }
        if key == "add_images":
            identifiers = [item.data(Qt.ItemDataRole.UserRole) for item in self.others.selectedItems()]
            if not 1 <= len(identifiers) <= 4:
                QMessageBox.warning(self, "Wybór operandów", "Wybierz 1–4 dodatkowe obrazy (łącznie 2–5).")
                return
            params["others"] = identifiers
        if key in ("diff", "abs_diff", "and", "or", "xor"):
            if self.peer.count() == 0:
                QMessageBox.warning(self, "Wybór operandów", "Otwórz drugi obraz przed wykonaniem operacji.")
                return
            params["other"] = self.peer.currentData()
        self.requested.emit(self.document_id, key, params)
