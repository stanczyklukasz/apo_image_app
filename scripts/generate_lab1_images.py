"""Generuje WŁASNE deterministyczne obrazy testowe LAB1 (PNG, format I/O).

Nie uruchamia żadnego algorytmu przetwarzania z OpenCV: zapis przez Pillow.
"""

from pathlib import Path

import numpy as np
from PIL import Image


TARGET = Path(__file__).resolve().parents[1] / "app" / "tests" / "fixtures" / "images"


def main() -> None:
    TARGET.mkdir(parents=True, exist_ok=True)
    # Dwumodalny: dwie duże grupy o poziomach ~40 i ~210, dolina między nimi.
    bimodal = np.full((256, 256), 42, dtype=np.uint8)
    bimodal[:, 128:] = 211
    bimodal[50:100, 65:120] = 35
    bimodal[140:220, 150:240] = 225
    Image.fromarray(bimodal).save(TARGET / "bimodalny.png")

    # 80..174 — obraz o zawężonym zakresie i bez skrajnej czerni/bieli.
    narrow = np.zeros((160, 256), dtype=np.uint8)
    for y in range(narrow.shape[0]):
        for x in range(narrow.shape[1]):
            narrow[y, x] = 80 + ((x + y // 4) % 95)
    Image.fromarray(narrow).save(TARGET / "zawężony_zakres.png")

    # Pełen zakres 0..255, histogram płaski.
    complete = np.zeros((144, 256), dtype=np.uint8)
    for y in range(complete.shape[0]):
        for x in range(256):
            complete[y, x] = x
    Image.fromarray(complete).save(TARGET / "pełny_zakres.png")

    rgb = np.zeros((96, 256, 3), dtype=np.uint8)
    for y in range(rgb.shape[0]):
        for x in range(rgb.shape[1]):
            rgb[y, x, 0] = x
            rgb[y, x, 1] = y * 2
            rgb[y, x, 2] = 255 - x
    Image.fromarray(rgb).save(TARGET / "kanały_rgb.png")

    # Każdy kanał RGBA ma własny rozkład; alfa obejmuje równomiernie 0..255.
    rgba = np.empty((96, 256, 4), dtype=np.uint8)
    rgba[:, :, :3] = rgb
    for x in range(256):
        rgba[:, x, 3] = x
    Image.fromarray(rgba, mode="RGBA").save(TARGET / "kanały_rgba.png")


if __name__ == "__main__":
    main()
