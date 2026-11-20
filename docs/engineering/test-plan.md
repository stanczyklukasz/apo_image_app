# Plan testów: algorytmy, GUI, zgodność, zaliczenie

## Piramida testów

1. **Unit / tiny arrays** — obowiązkowe dla każdego algorytmu, wartości oczekiwane liczone ręcznie; bez GUI i plików.
2. **Integration** — `OperationService`, `WorkspaceService`, I/O, tworzenie wyników, zapis i przełączanie dokumentów.
3. **UI / pytest-qt** — menu, skala, histogram, LUT, walidacje, zmiana operandów, progress/cancel.
4. **Golden images** — własne obrazy 8-bitowe, pliki źródłowe + oczekiwane rezultaty + parametry + notatki; wygenerowane przez algorytm wzorcowy tylko jako osobny oracle, nie test przez własną implementację.
5. **Manual smoke na docelowym OS** — próby przy realnym DPI, pełnym ekranie, plikach BMP/TIF/PNG/JPG, braku plików i pakiecie EXE.
6. **Peer QA / LAB5** — student z zewnątrz wykonuje scenariusze, zapisuje błędy, my naprawiamy i retestujemy.

## Reguła każdej jednostki

- Normal input; 0 i 255; pojedynczy piksel; stały obraz; całkowicie czarny i biały; maksymalny dopuszczalny parametr.
- Invalid: dtype, shape, 0 wymiar, różne rozmiary operandów, brak dokumentu, progi w złej kolejności.
- Non-mutation: `source.copy()` przed wywołaniem, po wywołaniu porównanie źródła.
- Metadata: dtype wyniku, shape, nowy UUID, poprawne kanały, zapis; opis parametrów obecny.
- Własny algorytm ma niezależny oracle lub małą macierz ręcznie policzoną; nie testujemy go przez drugi identyczny kod.

## Testy mechanizmu obrazu

- Pliki BMP/TIFF/PNG/JPEG: odczyt, zapis, ponowny odczyt. JPEG stratny: testujemy wymiary i tolerancję, nie dokładną równość wszystkich pikseli.
- Ścieżki Unicode i spacje; nieistniejące pliki; wybrany niewłaściwy format; anulowanie dialogu.
- RGBA obsługiwane przez obecny reader, histogram pomija alfa; użytkownik ma o tym informację; eksport do formatu nieobsługującego alfa daje komunikat.
- Duplikat nie współdzieli tablicy pikseli; zamknięcie widoku nie zamyka dokumentu obecnego w drugim widoku, chyba że użytkownik wyraźnie zamknie dokument.

## GUI: launcher i osobne top-level okna (ticket GUI-000..004)

- Test kontraktu `ABOUT-01`: przechwycenie `QMessageBox.about`, porównanie tytułu i **dokładnego tekstu**, SHA-256 (`docs/engineering/about-dialog-immutable.md`). Test po każdej migracji; nie „poprawiać” treści.
- `WindowManager`: zero/jeden/wiele obrazów, otwieranie, aktywacja, niezależne minimalizowanie/maksymalizowanie, wyrejestrowanie i brak wycieków referencji.
- `ImageWindow`: menu i narzędzia działają na jego własnym UUID nawet wtedy, gdy aktywne było inne okno; systemowe paski tytułu i niezależna geometria.
- `ToolWindow`: modeless; histogram i obraz widoczne równocześnie; zamknięcie narzędzia nie zamyka dokumentu; zamknięcie dokumentu bezpiecznie usuwa/odłącza narzędzie.
- `LauncherWindow`: lista odzwierciedla `WorkspaceService`, można przywrócić zminimalizowany obraz; minimalizacja launchera nie zamyka obrazów; zamknięcie launchera z dokumentami wymaga potwierdzenia.
- Zoom: 100%, Fit, fullscreen/Esc, 73%, Ctrl+wheel i zwykłe wheel. Wysokie DPI i (jeżeli dostępne) dwa monitory.
- `UX-001`: obok siebie/kaskadowo nie przesuwają okien pod pasek zadań; synchronizacja nie ma rekurencyjnego sprzężenia i da się ją odłączyć.
- Zanim nowe okna będą gotowe, istniejący MDI ma osobny smoke dla obowiązkowego LAB1: widoczne jednocześnie źródło i wynik, trzy tryby skali, brak utraty dokumentów.

## Testy manualnego histogramu

- Wszystkie wartości 0..255, przypadek 1×1, stały 128, RGB z różnymi kanałami, hist 0 i 255.
- `sum(counts[:, c]) == pixel_count`, bez `cv2.calcHist`, `np.histogram`, `np.bincount`.
- Dla histogramu [1,2,1] na 3 poziomach test liczności; średnia/mediana/std wobec wyniku ręcznego.
- Wykres 256 poziomów i jego `paintEvent`: ręczne skale, najwyższy słupek dochodzi do wierzchu wykresu, zero nie dzieli, resize zmienia skalę, brak `plt.bar`.
- Edycja LUT: zmiana roboczej kopii liczników, rollback/recalc, test walidacji `int>=0`, wykres oznaczony jako roboczy; drugi widok mapowania jasności jest EXTRA (L1-026); po edycji histogram źródłowy pozostaje zgodny z obrazem albo UI jednoznacznie sygnalizuje edytowalną kopię.

## LAB2 – testy matematyczne

- Dodawanie 2,3,5 obrazów; saturacja 255 vs tryb bez saturacji przez uprzednią transformację zakresu.
- Różnica ujemna i abs, overflow signed vs uint8, stała 0/2/ujemna (jeżeli dopuszczona przez kontrakt).
- NOT i AND/OR/XOR: nie tylko 0/255, ale `0b01010101` i `0b00111100`.
- Konwolucja dla 3×3 obrazów, test różnych masek i każdej polityki brzegowej osobno; sprawdzić narożnik i centralny piksel.
- Median 3/5/7/9 z pojedynczym zaszumionym pikselem, narożniki.
- Sobel x/y, 8 kierunków Kirsch; gradient i wahania znaku. Dla dopuszczonych procedur OpenCV testujemy dobranie macierzy/parametrów i realny wynik.
- Canny: test parametrów i wyniku `cv2.Canny` na prostym konturze; NIE wymagamy własnego kodu NMS/histerezy, jeśli zastosowano bibliotekę zgodnie z PDF.

## LAB3 – testy segmentacji

- Rozciąganie p1/p2 do q3/q4 na znanym wektorze, błędne zakresy.
- Dwa progi: zera, granice, oba progi identyczne, dwumodalny obraz.
- Otsu z małym bimodalnym histogramem, stały obraz, remis progów i wybrany tie-break.
- Adaptive: blok 3×3, 5×5, C, nierównomierne światło, brak dzielenia przez zero.
- GraphCut: poprawność min-cut na małym grafie 4–10 węzłów, znane segmenty i nasiona, bez nasion → błąd; GUI ROI seed.
- Morph 5×5 (cross/rect), erozja/dylacja/open/close z brzegu; binary validation.
- Skeleton: obiekt znika/nie znika, pojedyncza linia, rozwidlenie, stabilny punkt zakończenia.

## LAB4 – testy analizy

- Momenty i centroid na jednostkowym i 2×2 prostokącie; test przesunięcia figury.
- Area liczona w pikselach, perimeter zależny od zaakceptowanej definicji; nie porównywać bezpośrednio różnych definicji.
- `aspectRatio`, `extent`, `solidity`, `equivalentDiameter` kontrolować na prostokącie i figurze wklęsłej.
- Zero foreground, komponent o wysokości/szerokości 1, kilka rozłącznych obiektów, dziury.
- Eksport CSV sprawdzany na zgodność liczby kolumn i polskiego Excela.
- Hough: linia pozioma/pionowa/skośna, brak krawędzi → brak wykryć.

## LAB5/6 – acceptance QA

- Każdy zewnętrzny test ma: ID, wersję aplikacji, OS, obraz, kroki, oczekiwany wynik, faktyczny wynik, screen, severity, owner, status.
- `Blocker`: crash, zapis uszkadza plik, brak wymaganej funkcjonalności albo zakazany algorytm biblioteczny.
- `Major`: zły wynik algorytmu, niekompatybilność operandów bez walidacji, błędny zoom pełnoekranowy.
- `Minor`: niedoskonały opis, kosmetyka, drobny błąd UI.
- Test pakietu wykonywalnego na Windows z odpiętym środowiskiem developerskim, z próbnym folderem Unicode.

## Polecenia CI / developer

```
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run pyright
```

W repo istnieją gotowe skrypty `scripts/check.ps1`, `scripts/test.ps1`. Uruchamiać na docelowym Windows. Jeśli PySide6 albo pyright nie ma w danym środowisku, jawnie wpisać „nie uruchomiono”.

## Obecna migawka walidacyjna

- 2026-11-20 w środowisku audytu: `PYTHONPATH=app/src pytest -q app/tests/test_histogram.py` → 19 passed.
- W środowisku audytu PySide6 nie jest zainstalowane → **nie ma potwierdzenia startu pełnej aplikacji i testów GUI**. To nie jest raport o Windows użytkownika.
