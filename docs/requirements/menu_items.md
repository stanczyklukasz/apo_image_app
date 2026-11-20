# Docelowe menu APO Studio — propozycja (nie stan bieżącego kodu)

**Podstawa:** LAB1 wymaga operacji plikowych, wielu obrazów, trzech skal, histogramu z LUT i operacji punktowych; LAB2–4 rozszerzają działania. Konkretne nazwy i skróty są projektową propozycją, nie literalnymi wymaganiami PDF.

## Plik

- Otwórz… (`Ctrl+O`); Zapisz (`Ctrl+S`); Zapisz jako… (`Ctrl+Shift+S`); Zamknij dokument (`Ctrl+W`); Zakończ.
- Obsługa plików: BMP, TIF/TIFF, PNG, JPG/JPEG, zgodnie z kontraktem I/O.

## Edycja

- Duplikuj obraz (`Ctrl+D`); ewentualne `Cofnij` tylko jeśli zaimplementowano historię operacji (poza obowiązkowym zakresem).

## Widok

- Pojedynczy obraz; Porównanie; Siatka; Dopasuj do okna; 100% (naturalna rozdzielczość); Pełny ekran (`F11`, wyjście `Esc`); Powiększ, Pomniejsz, Skala…; Pokaż/ukryj panel histogramu; Pokaż/ukryj listę obrazów.
- Trzy skale (fit, fullscreen, 1:1) wymagane są przez LAB1. Pozostałe to UX extras, ale zakładamy je w naszym wydaniu LAB1.

## Obraz / Histogram — LAB1

- Tablica LUT (widok i edycja), Histogram i statystyki, Rozciąganie histogramu, Equalizacja selektywna, Negacja, Rekwantyzacja, Progowanie binarne, Progowanie odwrotne z zachowaniem szarości.
- Progowania ustawiają próg przy widocznym histogramie.

## Operacje — LAB2

- Arytmetyka: sumowanie 2–5, dodaj liczbę, pomnóż przez liczbę, różnica/abs różnica, tryby wysycenia.
- Logiczne: NOT, AND, OR, XOR, konwersja masek.
- Filtry: wygładzanie (3 maski), wyostrzanie (3 Laplasjany), Sobel, Kirsch (8), mediana (3/5/7/9), Canny.
- Wspólne pola obsługi brzegów.

## Segmentacja i Morfologia — LAB3

- Rozciąganie p1/p2→q3/q4; 2 progi; Otsu; adaptacyjne; GraphCut.
- Erozja, dylacja, otwarcie, zamknięcie, szkieletyzacja.

## Analiza — LAB4

- Analiza obiektu binarnego, raport cech, eksport CSV, Hough albo inpainting (wybór LAB4 z2 nadal otwarty).

## Pomoc

- Skróty/Instrukcja; O programie.

## Zasady kontekstu

Akcje operacji obrazu nieaktywne bez aktywnego dokumentu. Operacje wymagające szarości jasno zgłaszają, dlaczego wybrano niedozwolony RGB. W trybie porównania operacje jednoargumentowe działają na **jawnie aktywnym dokumencie**, a nie „pierwszym widocznym”.

## Uwaga o stanie obecnym

W archiwum `feat_apo1` obecnie dostępne są głównie: Otwórz, Zapisz, Zapisz jako, Zamknij, Duplikuj, Wyświetl LUT, O programie. Komendy „Okno → Obok siebie/Kaskadowo” są zakomentowane. Cała reszta to **plan**, a nie zaimplementowane polecenia.
