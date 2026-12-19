# Polityka implementacji algorytmów

## Reguła źródłowa

PDF konkretnego zadania określa zakres metody i obowiązujące zakazy.
Zakres zgody na OpenCV od LAB2 zad. 2 obejmuje także LAB3 i LAB4 zgodnie
z doprecyzowaniem użytkownika. [DEC-10](../decisions/decision-log.md)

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
| LAB3–4 | **TAK** | Dobrać OpenCV do metody i kryteriów odbioru z PDF. W LAB3 wariant segmentacji grafowej ustala DEC-06, a w LAB4 wybór zad. 2 ustala DEC-08. |

Odebrana morfologia LAB3 korzysta z `cv2.getStructuringElement`, `cv2.erode`
i `cv2.dilate`. Zachowuje kontrakt `uint8`, elementy 5×5 i neutralne brzegi.
Aktualny plan wykorzystania OpenCV w LAB3 i LAB4 jest w [backlogu](../../backlog/opencv-refactor.md).

Źródło zgody LAB2: `docs/LAB2_APOZ2026_2027.pdf`, strona 1, instrukcja pomiędzy zad.1 a zad.2: „Proszę dołączyć bibliotekę OpenCV i korzystać z niej przygotowując poszczególne funkcjonalności.” W zad.1 jest wcześniejszy bezpośredni zakaz, który ma pierwszeństwo dla zad.1.

## Rejestr wywołań bibliotecznych

Każdy ticket wykorzystujący gotową procedurę zapisuje w opisie lub dokumentacji algorytmu:

1. nazwę funkcji i argumenty (np. `cv2.filter2D`, maska, `borderType`);
2. źródło dopuszczenia (LAB, zadanie, fragment PDF lub DEC-10);
3. jaki fragment logiki zostaje napisany samodzielnie (walidacja, maska, strategia brzegu, prezentacja, testy);
4. test wyniku na małej macierzy lub obrazie; w razie niedostępności biblioteki — jawny NOT_RUN.

## Zakazy niepodlegające obejściu

- Nie zastępować ręcznego histogramu `cv2.calcHist`, `numpy.histogram`, `numpy.bincount`, ani analogicznym API.
- Nie rysować histogramu generatorem wykresów słupkowych; `QPainter.drawLine` / `drawRect` po samodzielnym obliczeniu `max_count` i `height` jest zgodne z PDF.
- Ręczne rozciąganie, equalizacja, negacja i progowanie LAB1 oraz arytmetyka LAB2 zad. 1 pozostają jawne.

## Integralność obliczeń i UI

Kod w `algorithms/` nie zależy od GUI. Źródło pozostaje niezmienione; wynik w nowym dokumencie. Stosuj szerszy typ pośredni, walidację dtype/shape, wyjątki czytelne dla GUI. QThread zapobiega blokowaniu GUI, **nie gwarantuje** szybszego obliczenia algorytmu. Testy: małe macierze, wartości skrajne, brak mutacji, parametry niepoprawne.
