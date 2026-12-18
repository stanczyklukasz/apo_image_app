# L3-002 — progowanie dwoma progami

## Goal

Użytkownik wybiera dwa progi przy histogramie obrazu szarego i otrzymuje maskę
binarną w osobnym oknie, gotową do zapisu lub kolejnej operacji.

## Course requirements

[LAB3 zad. 2](../../docs/Lab3_APOZ2026_2027.pdf), str. 1,
[L3-002](../../docs/requirements/lab-03.md#backlog-implementacyjny)
i [W3, str. 5](../../docs/lectures/AlgorytmyPO-Z-2026_2027_3z4_W3seg_anal_grabcut_impating.pdf#page=5).

## Constraints

Wejście to niepusta tablica 2D `uint8`, wyjście to nowa tablica o tym samym
kształcie i typie z wartościami 0 i 255. Dopuszczalne progi całkowite spełniają
`0 <= t1 <= t2 <= 255`. Oba końce należą do przedziału. LUT i jej zastosowanie
wykonujemy jawnie. Narzędzie pracuje na dokumencie wybranym przez UUID.

## Current state

`point.py` ma wspólną walidację progów oraz ręczne
nakładanie LUT. `HistogramPlot` rysuje ręcznie słupki i pojedynczy próg LAB1.
`WindowManager` zarządza niemodalnymi narzędziami, obliczeniami i wynikami.

## Design

Algorytm w `point.py` buduje LUT przedziałową. Niemodalny
`ThresholdRangeWindow` pokazuje histogram, progi i walidację.
`HistogramPlot` obsługuje podświetlenie zakresu oraz znaczniki jego końców
i dotychczasową metodę ustawienia pojedynczego progu.
`ImageWindow` udostępnia akcję, a `WindowManager` pobiera histogram i kieruje
operację do istniejącego workera.

## Implementation steps

1. Dodać testy przykładu `[79, 80, 120, 121]` i przypadków granicznych.
2. Zaaplikować ręcznie LUT przedziałową w algorytmie bez zależności Qt.
3. Dodać narzędzie z dwoma progami oraz akcję w `Lab 3`.
4. Sprawdzić wynik z właściwego obrazu, zapis i dokumentację.

## Tests and verification

Testy liczbowe sprawdzają oba końce przedziału, skrajne i równe progi, błędne
parametry, niewłaściwy obraz oraz niezmienność pikseli źródła. Test Qt
uruchamia polecenie z menu, zmienia progi, sprawdza oznaczenia, przełącza
aktywne okno, weryfikuje maskę i zapisuje PNG. Regresja obejmuje wcześniejsze
narzędzia LAB1–3.

## Progress

- [x] Potwierdzono wymaganie PDF i binarny wariant w W3.
- [x] Algorytm i testy liczbowe.
- [x] Narzędzie, akcja i test integracyjny.
- [x] Akceptacja zadania przez użytkownika.

## Decisions / deviations

Użytkownik polecił wdrożyć L3-002 przy otwartym odbiorze LAB2. Wybrany wariant
to binarna maska z obydwoma granicami w przedziale, zgodnie z planem LAB3.

## Result

Wdrożono akcję `Lab 3 / Progowanie dwoma progami…`. Testy liczbowe i kontroli
polityki dały 34 PASS. Regresja na Windows z Qt offscreen dała 183 PASS po
wyłączeniu dwóch znanych testów LAB2 W2. Pełny pytest zatrzymuje się na
brakującym imporcie `kirsch_filter`. Ruff, kontrola formatowania i Pyright
zgłaszają dotychczasowe problemy repozytorium. Status `ACCEPTED` na podstawie
akceptacji użytkownika. Scenariusz ręczny zapisano w backlogu do regresji.
