import numpy as np
from numpy.typing import NDArray

def count_histogram(pixels: NDArray[np.uint8]) -> NDArray[np.int64]:
    """
        The algorithm for creating the LUT.
        ```
            Start
                Wstawdo tablicy  h(Z) (0/1 < Z < M/Lmax) wartości zero.
                For wszystkich elementów P obrazu do:
                    Begin.
                        Zwiększ h(f(P))o 1.
                    End.
            Koniec algorytmu.
        ```
    """

    if pixels.dtype != np.uint8:
        raise ValueError("Tablica LUT obsługuje obrazy uint8 (poziomy 0–255).")

    if pixels.ndim != 2 and not (pixels.ndim == 3 and pixels.shape[2] in (3, 4)):
        raise ValueError("Oczekiwano obrazu w szarości, RGB lub RGBA.")

    # Shape contains (height, width) in pixels
    height, width = pixels.shape[:2]

    if height == 0 or width == 0:
        raise ValueError("Nie można policzyć tablicy LUT pustego obrazu.")

    channel_count = 1 if pixels.ndim == 2 else 3

    counts = np.zeros((256, channel_count), dtype=np.int64)

    for y in range(height):
        for x in range(width):
            if channel_count == 1:
                intensity = int(pixels[y, x])
                counts[intensity, 0] += 1
            else:
                for channel in range(channel_count):
                    print(pixels)
                    intensity = int(pixels[y, x, channel])
                    counts[intensity, channel] += 1

    return counts
