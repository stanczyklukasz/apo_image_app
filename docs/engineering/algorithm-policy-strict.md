# Polityka implementacji algorytmów — checkpoint 2026-11-20

## Reguła źródłowa

**PDF konkretnego zadania rozstrzyga, co wolno wywołać z OpenCV.** Przykłady wykładowe pomagają zrozumieć metodę, ale nie mogą uchylić zakazu w PDF. NumPy służy jako kontener danych; gotowy odpowiednik zakazanego algorytmu nie jest obejściem zakazu.

| Zakres | OpenCV jako gotowy algorytm | Wymóg realizacji |
|---|---|---|
| Wczytywanie / zapisywanie | **TAK** w adapterze infrastruktury | Zachować typ i kolejność kanałów, test I/O |
| LAB1 zad.2 | **NIE** dla liczenia histogramu/LUT | Ręczne liczniki przez piksele; edycja kopii liczników |
| LAB1 zad.3 | **NIE**, również `plt.bar`, `QBarSeries` | Ręczna normalizacja + rysowanie słupków `QPainter` w pętli |
| LAB1 zad.4–5 | **NIE** (PDF zakazuje) | Ręczne algorytmy, jawne obliczenia piksela i wyniki |
| LAB2 zad.1 | **NIE** (PDF zakazuje) | Arytmetyka 2–5 operandów, clamp/wcześniejsze zawężenie |
| LAB2 zad.2 | **TAK** (wskazanie z PDF bezpośrednio przed zad.2) | Poprawne logiczne operacje bitowe; ze względu na prostotę własne `&`, `|`, `^`, `~` są zalecane, nie obowiązkowe |
| LAB2 zad.3 | **TAK** | Maski z W2 i PDF, trzy reguły brzegu; `cv2.filter2D` itp. dozwolone, ale wybór masek i parametry własne |
| LAB2 zad.4 | **TAK** | Mediana 3/5/7/9 i **wszystkie 3 reguły brzegów**, nie wystarczy bezrefleksyjne `cv2.medianBlur` |
| LAB2 zad.5 | **TAK** | `cv2.Canny` dozwolone; GUI parametry i testy wyników |
| LAB3–4 | **BRAK OGÓLNEJ ZGODY** | Dla każdej funkcji sprawdzić odpowiedni PDF. Nie stosować automatycznie `cv2.grabCut`, `cv2.HoughLines` itd. |

Wyjątek na późniejsze jawne polecenie użytkownika: LAB3 zad.3 w `morphology.py`
korzysta z `cv2.getStructuringElement`, `cv2.erode` i `cv2.dilate`. Zachowuje
kontrakt uint8, elementy 5x5 i neutralne brzegi. Źródłem zgody jest instrukcja
użytkownika, nie rozszerzenie zgody LAB2 z PDF; zobacz dziennik decyzji.

Źródło zgody LAB2: `docs/LAB2_APOZ2026_2027.pdf`, strona 1, instrukcja pomiędzy zad.1 a zad.2: „Proszę dołączyć bibliotekę OpenCV i korzystać z niej przygotowując poszczególne funkcjonalności.” W zad.1 jest wcześniejszy bezpośredni zakaz, który ma pierwszeństwo dla zad.1.

## Rejestr wywołań bibliotecznych

Każdy ticket wykorzystujący gotową procedurę zapisuje w opisie lub dokumentacji algorytmu:

1. nazwę funkcji i argumenty (np. `cv2.filter2D`, maska, `borderType`);
2. źródło dopuszczenia (LAB, zadanie, fragment PDF);
3. jaki fragment logiki zostaje napisany samodzielnie (walidacja, maska, strategia brzegu, prezentacja, testy);
4. test wyniku na małej macierzy lub obrazie; w razie niedostępności biblioteki — jawny NOT_RUN.

## Zakazy niepodlegające obejściu

- Nie zastępować ręcznego histogramu `cv2.calcHist`, `numpy.histogram`, `numpy.bincount`, ani analogicznym API.
- Nie rysować histogramu generatorem wykresów słupkowych; `QPainter.drawLine` / `drawRect` po samodzielnym obliczeniu `max_count` i `height` jest zgodne z PDF.
- Nie zastępować ręcznego rozciągania/equalizacji/negacji/progowania oraz arytmetyki LAB2 zad.1 odpowiednikami NumPy/SciPy/OpenCV.
- Gotowe funkcje zaakceptowane dla LAB2 zad.2–5 nie dają zgody na ich używanie w LAB1 lub LAB3/4.

## Integralność obliczeń i UI

Kod w `algorithms/` nie zależy od GUI. Źródło pozostaje niezmienione; wynik w nowym dokumencie. Stosuj szerszy typ pośredni, walidację dtype/shape, wyjątki czytelne dla GUI. QThread zapobiega blokowaniu GUI, **nie gwarantuje** szybszego obliczenia algorytmu. Testy: małe macierze, wartości skrajne, brak mutacji, parametry niepoprawne.
