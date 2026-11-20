# APO Studio — ściągawka do kodu LAB 1

**Dotyczy wersji:** `apo_studio_lab1_histogramy_osobne_gui_2026-11-20.zip`  
**Podstawa:** `docs/LAB1_APOZ2026_2027.pdf` i `docs/AlgorytmyPO-Z-2026_2027_1z4_W1.pdf`.  
**Uwaga:** numery linii odnoszą się do wskazanej wersji ZIP. W nowszych commitach mogą się przesunąć.

## 1. Cztery pytania, które prawdopodobnie padną

| Pytanie | Otwórz plik i pokaż |
|---|---|
| Gdzie liczymy histogram? | `app/src/apo/algorithms/histogram.py`, `count_histogram()`, 11–42 |
| Skąd są piksele? | `app/src/apo/infrastructure/image_io/opencv_reader.py`, `read()`, 12–78; dane w `ImageDocument.pixels` |
| Gdzie liczymy wysokość słupków? | `app/src/apo/ui/histogram_plot.py`, `paintEvent()`, 47–60 |
| Gdzie ręcznie rysujemy? | Ten sam plik, `QPainter` i `drawRect()` w linii 60 |

**Odpowiedź w 20 sekund:** „OpenCV służy mi wyłącznie do dekodowania pliku na tablicę pikseli. Potem ręcznie przechodzę po pikselach, zwiększam odpowiedni licznik dla poziomu jasności 0–255, wyszukuję największą liczność, normalizuję wysokości słupków do rozmiaru obszaru rysowania i za pomocą `QPainter.drawRect()` rysuję 256 słupków. Nie korzystam z gotowych wykresów ani `cv2.calcHist()`”.

## 2. Droga od kliknięcia do wykresu

1. `ui/image_window.py:42–47` — menu „Analiza → Histogramy kanałów…” lub „Histogram i progowanie…”.
2. `ui/window_manager.py:197–233` — `show_histogram(document_id)` wybiera tryb szary lub RGB/RGBA i otwiera okna.
3. `application/workspace_service.py:37–43` (szarości) lub `window_manager.py:218–226` (kolory) — wywołanie `count_histogram()`.
4. `algorithms/histogram.py:11–42` — pętla po pikselach wypełnia tablicę liczników.
5. `ui/histogram_window.py:77–88` (szarości) lub `ui/channel_histogram_window.py:47–56` (RGB/RGBA) — przekazanie danych do wykresu i wyliczenie statystyk.
6. `ui/histogram_plot.py:32–67` — ręczne narysowanie osi, 256 słupków i ewentualnie znacznika progu.

## 3. W jaki sposób pobieramy piksele?

`bootstrap.py:21` tworzy serwis, do którego wstrzykiwany jest `OpenCvImageReader`. Sam odczyt jest w `opencv_reader.py`:

```python
encoded = np.frombuffer(path.read_bytes(), dtype=np.uint8)
decoded = cv2.imdecode(encoded, cv2.IMREAD_UNCHANGED)
```

- `path.read_bytes()` czyta bajty pliku;
- `np.frombuffer()` reprezentuje je w tablicy bajtów;
- `cv2.imdecode()` **dekoduje format pliku** (np. PNG/JPG) do tablicy wartości pikseli;
- tablica po odczycie jest 8-bitowa (`np.uint8`); dane o większej głębokości są odrzucane;
- dla RGB/RGBA `opencv_reader.py:52–78` ręcznie zmienia kolejność kanałów z BGR/BGRA na RGB/RGBA, ale **nie liczy histogramu**;
- odczytane piksele trafiają do `ImageDocument.pixels` (`domain/image_document.py:9–14`).

**Indeksowanie:** obraz szary: `pixels[y, x]`; kolorowy: `pixels[y, x, channel]`. `y` to wiersz, `x` to kolumna; kanały: 0=R, 1=G, 2=B, 3=A. Obrazy szare mają kształt `(wysokość, szerokość)`, RGB `(wysokość, szerokość, 3)`, RGBA `(wysokość, szerokość, 4)`.

**Jak wyświetlamy piksele?** `ui/image_adapter.py:6–21` konwertuje tablicę do `QImage`; `ui/image_view.py:47–53` tworzy `QPixmap` i pokazuje go w `QGraphicsView`. To inna ścieżka niż liczenie histogramu.

## 4. Jak ręcznie liczymy histogram?

Plik `algorithms/histogram.py`, funkcja `count_histogram()`:

```python
counts = np.zeros((256, channel_count), dtype=np.int64)
for y in range(height):
    for x in range(width):
        if channel_count == 1:
            intensity = int(pixels[y, x])
            counts[intensity, 0] += 1
        else:
            for channel in range(channel_count):
                intensity = int(pixels[y, x, channel])
                counts[intensity, channel] += 1
```

- Zaczynamy od **256 zer** na kanał.
- Dla każdego piksela odczytujemy poziom 0–255.
- `counts[intensity, channel] += 1` zlicza piksel; to jest sedno algorytmu z wykładu W1.
- `np.zeros` jedynie tworzy pustą tablicę, **nie jest gotową procedurą histogramu**.
- Wynik `counts[poziom, kanał]`: np. `counts[128,0] = 23` oznacza 23 piksele o wartości 128 w pierwszym kanale.

Przykład testowy: obraz `[[0,0],[128,255]]` ma `H(0)=2`, `H(128)=1`, `H(255)=1`, reszta 0. Suma liczności = liczba pikseli = 4. Rzeczywisty test: `app/tests/test_histogram.py:9–22`.

**RGB/RGBA:** osobny histogram dla każdego kanału; `window_manager.py:218–231` używa `include_alpha=True`. Okno każdego kanału jest definiowane w `ui/channel_histogram_window.py:27–61`. W niezmienionym narzędziu LUT liczby dla RGBA nadal obejmują tylko RGB (patrz `histogram.py:3–4,16–17`).

**Ograniczenie:** aktualny `OpenCvImageReader` nie obsługuje 16-bitów; nie jest to wymagane w przyjętym zakresie LAB 1.

## 5. Jak obliczamy wysokość i pozycję słupka?

Plik `ui/histogram_plot.py`, `paintEvent()`:

```python
max_count = 0
for intensity in range(256):
    max_count = max(max_count, int(self._values[intensity]))

if max_count > 0:
    for intensity in range(256):
        h = int(self._values[intensity]) * height / max_count
        x0 = left + intensity * width / 256
        x1 = left + (intensity + 1) * width / 256
        if h > 0:
            painter.drawRect(QRectF(x0, base_y - h, max(0.1, x1-x0), h))
```

**Wzór:** `wysokość_słupka = liczność_danego_poziomu / liczność_maksymalna * wysokość_obszaru_rysowania`.

Przykład: jeśli `Hmax=1000` i obszar ma 200 px wysokości, słupki z licznościami 1000, 500, 250 mają wysokości odpowiednio 200, 100, 50 px.

- `max_count` wyszukujemy **ręcznie** w pętli (linie 47–49).
- `height` to wysokość dostępnego obszaru **po odjęciu marginesów**, nie wysokość całego okna (linie 37–40).
- `x0/x1` dzielą szerokość obszaru na 256 części (linie 57–58).
- `base_y-h` uwzględnia fakt, że współrzędna Y w Qt rośnie w dół — dodatni słupek musi zaczynać się powyżej podstawy.
- Dla pustego histogramu `max_count=0` program nie dzieli przez zero; nie rysuje słupków.
- Po zmianie rozmiaru okna `paintEvent()` korzysta z nowej szerokości i wysokości, więc wykres sam się skaluje.

## 6. Na czym polega ręczne rysowanie?

W `ui/histogram_plot.py:32–67`:

1. `QPainter(self)` przygotowuje rysowanie na własnym widżecie Qt.
2. `fillRect` wypełnia tło; `drawLine` rysuje osie X i Y (linie 34–46).
3. Pętla po 256 poziomach oblicza prostokąt dla każdej liczności (linie 54–60).
4. `drawRect(QRectF(...))` rysuje pojedynczy słupek. To **prymityw graficzny**, a nie biblioteka wykresowa.
5. Przy progowaniu `drawLine` rysuje dodatkowo **pionowy, przerywany znacznik progu** (`histogram_plot.py:61–66`).

**Związek z wykładem W1:** na slajdzie „Generowanie wykresu słupkowego z tablicy LUT” wykład wymaga: znaleźć maksimum, przygotować ramkę i osie, obliczyć współczynnik normalizacji, przejść po LUT, unormować wartość i narysować słupek. **Kod realizuje właśnie tę kolejność**.

**Uwaga o „wykresie liniowym”:** w tej wersji nie ma osobnego wykresu liniowego histogramu (łamanej). Są: histogram słupkowy, linie osi i opcjonalna pionowa linia progu. „Liniowe rozciąganie histogramu” to nazwa **operacji przekształcania jasności**, nie typ wykresu.

## 7. Statystyki: skąd średnia, mediana, odchylenie?

`algorithms/histogram_stats.py:23–60`, `histogram_stats(counts)`:

- **Liczba pikseli** `N = suma H(i)`.
- **Średnia** `μ = suma(i * H(i)) / N`.
- **Mediana**: przechodzimy po poziomach rosnąco, kumulując liczności do środkowego piksela/środkowych pikseli.
- **Odchylenie standardowe populacji** `σ = sqrt( suma(H(i) * (i-μ)^2) / N )`.
- **Minimum i maksimum**: pierwszy i ostatni poziom o niezerowej liczności.

Ręczne obliczenia działają na już wyznaczonym histogramie; nie trzeba ponownie przechodzić przez cały obraz.

## 8. Progowanie — gdzie kod i co robi?

- Wybór progu: `ui/histogram_window.py:44–74` (`QSlider`, `QSpinBox`, sygnał `threshold_requested`).
- Pionowy znacznik progu: `ui/histogram_plot.py:61–66` (`drawLine`).
- Przekazanie progu do algorytmu: `ui/window_manager.py:311–315`.
- **Właściwe algorytmy**: `algorithms/point.py:51–59`, `threshold_binary()` i `threshold_inverse_gray()`.

**Binarne:** dla `p <= t` wpisujemy 0, dla `p > t` — 255.  
**Odwrotne z zachowaniem szarości:** dla `p <= t` zachowujemy `p`, dla `p > t` wpisujemy 0.  
Próg zmienia się suwakiem/polem, a obraz wynikowy powstaje po kliknięciu odpowiedniego przycisku. Źródła nie modyfikujemy.

## 9. Inne algorytmy LAB 1 — gdzie je wskazać?

Wszystkie znajdują się w `app/src/apo/algorithms/point.py` i działają na obrazie w skali szarości:

| Operacja | Funkcja | Linie | Zasada |
|---|---|---|---|
| Negacja | `negate()` | 35–36 | `255 - p` |
| Ponowna kwantyzacja | `requantize()` | 39–48 | Przydział do wybranej liczby przedziałów i mapowanie na poziomy wyjściowe |
| Progowanie binarne | `threshold_binary()` | 51–53 | `p<=t` → 0, `p>t` → 255 |
| Progowanie odwrotne | `threshold_inverse_gray()` | 56–59 | `p<=t` → p, `p>t` → 0 |
| Rozciąganie liniowe | `stretch_linear()` | 67–101 | Zamiana zakresu `[p_min,p_max]` na `[q_min,q_max]` |
| Equalizacja selektywna | `equalize_selective()` | 104–125 | Dystrybuanta histogramu (CDF) służy do budowy tablicy odwzorowania |

`_apply_lut()` (`point.py:18–27`) ręcznie przechodzi po pikselach i przypisuje im wartości z utworzonej tablicy mapowania `mapping[p]`. **Nie jest to wywołanie gotowego algorytmu OpenCV.**

## 10. Czym jest LUT i gdzie ją edytujemy?

- Histogram jako tabela liczności: `algorithms/histogram.py`, wynik `counts[poziom, kanał]`.
- Widok/edycja tabeli: `ui/lut_dialog.py`, `HistogramTableModel` (w szczególności `setData()`, linie 58–70), `QTableView` w `LutDialog` (linie 125–179).
- Edytujemy kopię roboczą liczników i możemy je zresetować (`restore()`); samo zmienienie licznika **nie zmienia obrazu**.
- Dodatkowa zakładka przekodowania `p→q`: `MappingTableModel` (`lut_dialog.py:78–123`), zastosowanie do nowego obrazu z `point.py:30–32`.
- Przesuwanie tabeli o 1, 10, 50: `lut_dialog.py:163–173`.

## 11. Co odpowiada za okna i aktualizację wyniku?

- Mały launcher: `ui/main_window.py`, `MainWindow`.
- Osobne okno obrazu i menu: `ui/image_window.py`, `ImageWindow`.
- Zarządzanie oknami: `ui/window_manager.py`, `WindowManager`.
- Okno histogramu szarości / progowania: `ui/histogram_window.py`, `HistogramWindow`.
- Osobne okna RGB/RGBA: `ui/channel_histogram_window.py`, `ChannelHistogramWindow`.
- Rysowanie histogramu: `ui/histogram_plot.py`, `HistogramPlot`.
- Praca w tle: `ui/operation_worker.py`, `ImageOperationJob` / `QThreadPool`.
- Tworzenie obrazu wynikowego: `ui/window_manager.py:334–344`, `application/operation_service.py:27–40`.

**Uwaga o wątkach:** `QThreadPool` zabezpiecza płynność GUI podczas obliczeń; nie należy obiecywać, że automatycznie przyspiesza pętle Pythona.

## 12. Pytania na obronie — krótkie odpowiedzi

**Dlaczego 256 słupków?** — Bo dla danych 8-bitowych kanał może mieć 256 wartości: od 0 do 255.

**Dlaczego tablica ma typ `int64`, skoro obraz jest `uint8`?** — Intensywność mieści się w `uint8`, ale licznik pikseli może przekroczyć 255. Dlatego liczniki mają szerszy typ.

**Jak sprawdzić poprawność histogramu?** — Suma liczników dla każdego kanału musi być równa liczbie pikseli `width * height`. Można to sprawdzić na macierzy 2×2.

**Czy `np.zeros` łamie zakaz gotowych algorytmów?** — Nie, tworzy tylko wypełnioną zerami tablicę; wszystkie piksele zliczamy we własnych pętlach.

**Dlaczego OpenCV pojawia się w projekcie?** — Do odczytu formatów obrazów, zgodnie z przyjętymi zasadami LAB 1. Nie używamy `cv2.calcHist()`, `cv2.equalizeHist()` ani `cv2.threshold()` do algorytmów LAB 1.

**Czy histogram RGB jest jednym histogramem?** — Nie. Dla każdego kanału liczymy osobne 256 liczników. W aktualnym GUI kanały otwierają się w osobnych oknach; dla RGBA również kanał alfa.

**Co oznacza kanał alfa?** — To dane przezroczystości, osobno od R/G/B. Histogram A zlicza wartości alfa dla wszystkich pikseli, także całkowicie przezroczystych.

**Jak zachowujemy rozmiar wykresu po zmianie okna?** — `paintEvent()` korzysta z bieżących wymiarów widgetu, odejmuje marginesy i ponownie przelicza wysokość i położenie słupków.

**Dlaczego ujemny `y` w rysowaniu?** — W Qt oś Y rośnie w dół. `base_y-h` pozwala rysować słupek ku górze.

**Co jeśli histogram ma wszystkie liczniki równe 0?** — Kod sprawdza `max_count > 0`, więc nie wykona dzielenia przez zero.

**Co odróżnia LUT histogramu od LUT przekodowania?** — Pierwsza przechowuje liczby pikseli dla poziomów 0–255, druga przypisuje każdej jasności wejściowej jasność wyjściową.

**Czy program modyfikuje oryginał?** — Operacje tworzą nową tablicę pikseli i osobny `ImageDocument` (patrz `OperationService` / `WindowManager`).

**Czy wykres jest generowany przez Matplotlib?** — Nie. W tej implementacji wykres powstaje bez Matplotlib, bez gotowych serii i bez generatora słupków.

## 13. Otwieranie kodu podczas prezentacji

W VS Code: `Ctrl+P`, wpisz `histogram.py`, `histogram_plot.py`, `opencv_reader.py` lub `point.py`. Gdy jest kilka podobnych nazw, podaj pełną ścieżkę. `Ctrl+G` przechodzi do wybranego numeru linii, a `Ctrl+Shift+F` wyszukuje funkcję w projekcie.

**Sugerowana kolejność demonstracji (3 min):**

1. Pokaż `OpenCvImageReader.read()` — skąd są piksele.
2. Pokaż `count_histogram()` — ręczne zliczanie.
3. Pokaż `HistogramPlot.paintEvent()` — maksymalna liczność, wzór na `h`, `drawRect`.
4. Otwórz obraz RGBA i cztery osobne okna histogramów.
5. Pokaż statystyki oraz tablicę LUT.
6. Na obrazie monochromatycznym zmień próg i pokaż nowy obraz wynikowy.
7. Na pytanie o zgodność z wykładem wskaż slajd W1 „Generowanie wykresu słupkowego z tablicy LUT”.

---

**Nie myl:** „liniowe rozciąganie histogramu” (`point.py`) i „wykres liniowy” — obecny histogram jest **słupkowy**, zgodnie z LAB 1.  
**Nie obiecuj:** że aplikacja jest w pełni zweryfikowana na Windows lub że `QThreadPool` przyspiesza Python; to osobne kwestie od poprawności algorytmu.
