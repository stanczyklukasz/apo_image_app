# APO Studio — LAB 2: checkpoint pierwszej implementacji

**Źródła nadrzędne:** `docs/LAB2_APOZ2026_2027.pdf`; dla masek i przykładów: `docs/lectures/AlgorytmyPO-Z-2026_2027_2z4_W2.pdf`.

**Stan:** kod algorytmów i interfejsu został dodany, niezależne testy algorytmiczne przechodzą. Pełny GUI smoke/testy na Windows 11 **nie zostały wykonane**, więc **LAB 2 i tag `v0.2.0` nie są zatwierdzone**. LAB 1 uznany przez użytkownika za funkcjonalnie ukończony, ale wcześniej nie zamknięto formalnego Windows QA.

## Gdzie jest kod?

| PDF | Algorytmy | UI / integracja |
|---|---|---|
| Zadanie 1 (2 pkt) arytmetyka | `app/src/apo/algorithms/arithmetic.py` | `ui/lab2_window.py`, `ui/window_manager.py` |
| Zadanie 2 (1 pkt) logika | `app/src/apo/algorithms/logic.py` | j.w. |
| Zadanie 3 (5 pkt) maski i krawędzie | `app/src/apo/algorithms/filters.py` (`convolution`, `kirsch_filter`, `sobel_gradient`) | wybór maski i 3 polityk brzegów w narzędziu |
| Zadanie 4 (1 pkt) mediana | `app/src/apo/algorithms/filters.py` (`median_filter`) | rozmiar 3/5/7/9 i 3 rodzaje brzegów |
| Zadanie 5 (0,5 pkt) Canny | `app/src/apo/algorithms/filters.py` (`canny`) | dwa progi w narzędziu |

### Kontrakt algorytmiczny i przyjęte interpretacje

- LAB2/z1: **brak importu i użycia OpenCV**. Wszystkie obliczenia punktowe wykonują jawne pętle po pikselach, z pośrednimi obliczeniami w Python `int`/`np.int64`, aby uniknąć przepełnienia `uint8`.
- Dodawanie 2–5 obrazów **z wysyceniem**: suma, następnie obcięcie do 0..255. **Bez wysycenia**: uprzednie liniowe zawężenie każdego źródła do 0..floor(255/N), dopiero potem suma, tak jak opisuje PDF (wybraliśmy skalowanie, nie samą operację modulo).
- Dodawanie przez liczbę bez wysycenia: wstępne zawężenie źródła do bezpiecznego przedziału; dla stałej o module >255 nie istnieje niepusty zakres uint8 i pojawia się błąd. Ujemne stałe obsługiwane z wysyceniem.
- Mnożenie bez wysycenia: wstępne zawężenie górnego zakresu do floor(255/k); ujemny mnożnik w tym wariancie jest odrzucany, bo nie daje nieujemnego wyniku uint8 dla dodatnich pikseli.
- Zwykła różnica A−B: ujemne wyniki obcinamy do 0, różnica bezwzględna |A−B| zawsze bierze moduł. **To nasza jawna reprezentacja wyniku w 8-bitowej skali szarości**, do potwierdzenia z prowadzącą w razie potrzeby.
- LAB2/z2: operacje NOT/AND/OR/XOR na odpowiadających sobie bitach. Konwersja maski jest ściśle 0/1 ↔ 0/255. Maska 0/1 jest prezentowana w GUI jako 0/255 tylko wizualnie; jej tablica w `ImageDocument` pozostaje 0/1.
- LAB2/z3: maski opisane i widoczne w UI; warianty Laplasjanu: 4-sąsiedztwo, 8-sąsiedztwo oraz wersja wyostrzająca z wagą 5 w środku. Kierunki Kirscha: NW/N/NE/E/SE/S/SW/W — trzy sąsiednie wagi +5, pozostałe -3. `filter2D` działa z pośrednim `CV_64F` (brak utraty znaku), wynik pochodnych jest wyświetlany jako moduł i obcięty do 0..255. Dla wyostrzającej maski Laplasjanu wartości ujemne są obcinane bez modułu.
- Brzegi: `constant_input` = padding wejścia n, `constant_output` = nadanie n marginesowi gotowego wyniku, `reflect` = `cv2.BORDER_REFLECT`. Jawny padding i crop zapewniają zgodność również dla mediany.
- LAB2/z4/z5: gotowe `cv2.medianBlur` i `cv2.Canny` **są dozwolone** według instrukcji OpenCV po zadaniu 1 w oryginalnym PDF. Nie opisujemy ich jako samodzielnie implementowanych krok po kroku.
- Wszystkie algorytmy walidują mono/uint8, a operacje wieloargumentowe wymagają zgodnego kształtu. Oryginały nie są modyfikowane, wynik jest nowym dokumentem przez istniejący `OperationService`.
- **Nie zmieniono tekstu i tytułu „O programie”**, ani logiki progowania/LUT.

## Testy

- `app/tests/unit/algorithms/test_lab2_arithmetic_logic.py`
- `app/tests/unit/algorithms/test_lab2_filters.py`
- `app/tests/test_lab2_ui.py` (PySide6, test GUI — do uruchomienia na Windows)
- `docs/engineering/lab2-gui-smoke.md` — ręczna checklista na Windows 11.
- `app/tests/fixtures/images/lab2_*.png` — własne obrazy testowe.

### Weryfikacja Kirscha

`LAB 2 → Konwolucja - wybierz maskę` udostępnia osiem kierunków.
`kirsch_filter` wywołuje wspólny splot z `cv2.filter2D` w trybie `CV_64F`
i zwraca moduł wyniku obcięty do 0–255. Testy liczbowe sprawdzają każdy
kierunek i wszystkie trzy strategie brzegów. Natywny test Qt potwierdził
nowe okno wyniku po wybraniu kierunku N oraz zachowanie źródła.

W pełnym pytest raportowany jest teraz brak `sharpen_filter`.
Testy W2 oczekują również `smoothing_filter` i `sobel_filter`.
Statyczny test GUI W2 oczekuje selektora z 17 pozycjami, a bieżące
okno ma 15. Rozbieżności pozostają w zakresie `L2-015`.

## Co dalej?

1. Uruchom testy Windows i checklistę `docs/engineering/lab2-gui-smoke.md`.
2. Popraw wykryte usterki GUI i niejasności wyników (w szczególności politykę zwykłej różnicy oraz zasady bez wysycenia, jeśli prowadząca oczekuje innej reprezentacji).
3. Wykonaj regresję LAB 1 oraz lint/typowanie. Dopiero potem zaakceptuj `v0.2.0` i przejdź do LAB 3.

## UI - uproszczenie z 2026-11-20

Usunięto samodzielne menu `Progowanie` (pozostaje przy histogramie) i opisowy panel z dialogu LAB 2. Maski, parametry, listy operandów oraz zewnętrzne okna wyników są nadal dostępne. Wyczytanie zasad działania przeniesiono do `docs/LAB2_JAK_KORZYSTAC.md`. Zmiana nie dotyka matematyki algorytmów, LUT, ani treści dialogu `O programie`. Odbiór GUI nadal wymaga testu na Windows.

## Poprawka UX formularza LAB 2

W `app/src/apo/ui/lab2_window.py` przygotowano stały nagłówek (operacja i obraz A), przewijaną część środkową (dodatkowe obrazy i parametry) oraz stałą stopkę (wykonanie i zamknięcie). Elementy dodatkowych operandów, wraz z odświeżaniem, pojawiają się tylko dla wymagających ich działań. Stałe minimalne wysokości sekcji oraz elidowanie nazwy obrazu zapobiegają gwałtownym zmianom układu. Nie zmieniano silnika algorytmów ani interfejsów `WindowManager`.

Nowe testy GUI znajdują się w `app/tests/test_lab2_ui.py` i muszą przejść na Windows 11. Status LAB 2 nadal: implementacja, do odbioru, nie finalny release.


## Poprawka UX: brak pustych parametrów (najnowsza)

- `ui/lab2_window.py`: gdy operacja nie wymaga dodatkowych ustawień, cała grupa `Parametry` jest ukrywana; usunięto tekst `Brak dodatkowych parametrów`.
- Dotyczy `diff`, `abs_diff`, `not`, `and`, `or`, `xor`, `mask_8`, `mask_bin`.
- Dla działań potrzebujących ustawień grupa pozostaje widoczna. Lista dodatkowych obrazów pozostaje niezależna od widoczności parametrów.
- Nowy test GUI w `app/tests/test_lab2_ui.py` czeka na wykonanie na Windows 11 (PySide6).
- Algorytmy, histogramy, LUT, progowanie i `O programie` nie zostały zmodyfikowane.
