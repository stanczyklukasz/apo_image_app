# Granice i przykłady

## Dobre zależności

```text
MainWindow -> ImageApplicationService -> algorithms.histogram.calculate_histogram
                               \\-> Workspace

OpenCvImageReader -> ImageDocument / ndarray
```

## Złe zależności

```text
HistogramDialog -> cv2.calcHist(...)
ImageWidget -> manual threshold loops
algorithms.histogram -> QMessageBox
algorithms.convolution -> QFileDialog
Workspace -> MainWindow
```

## Gdzie umieścić nowy kod?

- "Przycisk/menu/dialog" -> `ui`.
- "Po kliknięciu wybierz dokument, uruchom operację i dodaj wynik" -> `application`.
- "Czym jest dokument i jaki ma stan" -> `domain`.
- "Jak matematycznie policzyć wynik piksel po pikselu" -> `algorithms`.
- "Jak odczytać PNG/TIFF/JPG/BMP z biblioteki" -> `infrastructure`.
