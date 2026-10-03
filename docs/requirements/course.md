# APO — wymagania ogólne aplikacji

Źródło bazowe: materiały do wykładu 1, 26.09.2026 oraz notatki organizacyjne projektu.

## Charakter aplikacji

- Aplikacja desktopowa.
- Główny interfejs w postaci typowego menu.
- Możliwość jednoczesnej pracy z wieloma obrazami.
- Obsługa obrazów monochromatycznych i kolorowych.
- Docelowo obsługiwane formaty: TIFF/TIF, PNG, JPEG/JPG, BMP.

## Operacje plikowe / dokumenty

Aplikacja ma umożliwiać:

- otwarcie obrazu;
- zapis obrazu;
- zapis pod nową nazwą (Save As);
- duplikowanie wczytanego obrazu;
- pozostawienie kilku obrazów otwartych równocześnie;
- prezentowanie obrazu źródłowego, operandów oraz wyniku operacji.

## Prezentacja obrazu

Aplikacja powinna umożliwiać co najmniej:

- wyświetlenie obrazu w naturalnej rozdzielczości;
- dopasowanie obrazu do dostępnego obszaru/okna;
- pracę z wieloma widokami/dokumentami;
- prezentowanie histogramu w kontekście obrazu i wyników przetwarzania.

## Biblioteki

- Język: Python 3.14.5, zgodnie z `.python-version` i decyzją użytkownika.
- GUI: PySide6.
- Reprezentacja obrazu w pamięci: NumPy `ndarray`.
- OpenCV jest częścią docelowego środowiska, ale gotowe implementacje algorytmów wolno stosować
  wyłącznie wtedy, gdy aktualne wymaganie zajęć na to pozwala.

## Zaliczenie techniczne

Na koniec semestru aplikacja ma być możliwa do przekazania/uruchomienia jako program wykonywalny
na środowisku demonstracyjnym wraz z zestawem obrazów testowych. Packaging zostanie dopracowany
po ustabilizowaniu aplikacji; nie optymalizujemy go na pierwszych laboratoriach.
