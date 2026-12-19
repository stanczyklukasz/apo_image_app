# L3-003 — automatyczny próg Otsu

## Goal

Polecenie `Lab 3 / Progowanie Otsu` tworzy maskę w osobnym oknie.
Wartość wybranego progu można odczytać z nazwy obrazu wynikowego.

## Course requirements

[LAB3 zad. 2](../../docs/Lab3_APOZ2026_2027.pdf), str. 1,
[L3-003](../../docs/requirements/lab-03.md#backlog-implementacyjny)
i [W3, str. 5–6](../../docs/lectures/AlgorytmyPO-Z-2026_2027_3z4_W3seg_anal_grabcut_impating.pdf#page=5).

## Constraints

Wejście to niepusta tablica 2D `uint8`. Wyjście obejmuje próg całkowity
i nową maskę `uint8` o wymiarach źródła. Piksele jaśniejsze od progu
dostają 255, a pozostałe 0. Histogram, wybór progu i maska powstają
z wykorzystaniem własnych operacji. Remis wygrywa najmniejszy próg.
Stały obraz daje próg równy jego jasności i czarną maskę.

## Current state

`count_histogram` liczy 256 poziomów, `threshold_binary` nakłada ręczną LUT,
a `ImageOperationJob` wykonuje zadania z nazwą ustaloną przed obliczeniami.

## Design

`threshold_otsu` w `point.py` utrzymuje sumy skumulowane liczebności i jasności
oraz porównuje dokładne ilorazy wariancji międzyklasowej. Zwraca próg i maskę
z jednego wywołania. `WindowManager` adapterem do workera tworzy wynik z nazwą
zawierającą próg. Worker przyjmuje również dotychczasowe tablice jako wynik
operacji o nazwie ustalonej przy uruchomieniu.

## Implementation steps

1. Dodać małe przykłady z progami wyznaczonymi ręcznie i przypadki brzegowe.
2. Wdrożyć wybór progu na histogramie i zastosować istniejącą LUT.
3. Dodać akcję i przekazać wyliczony próg z workera do nazwy wyniku.
4. Zweryfikować niezależność równoległych operacji i zapis maski.

## Tests and verification

Sprawdzić obraz dwumodalny, stały, remis progów z różnymi podziałami
i błędne wejście. Test Qt uruchamia operacje dla dwóch obrazów i sprawdza,
czy wyniki dostały właściwe progi, maski i plik PNG.

## Progress

- [x] Potwierdzono warunki L3-003 i dostępność ręcznego histogramu.
- [x] Algorytm i testy liczbowe.
- [x] Akcja oraz wynik z progiem w nazwie.
- [ ] Ręczna próba na pulpicie Windows.

## Decisions / deviations

Użytkownik polecił wdrożyć L3-003 przy otwartym odbiorze LAB2. Otsu korzysta
z działającego histogramu LAB1. Porównanie całkowitoliczbowe zapobiega
różnemu wyborowi przy matematycznie identycznej wariancji.

## Result

Wdrożono akcję `Lab 3 / Progowanie Otsu`. Testy celowane dały 65 PASS.
Regresja Qt offscreen na Windows dała 194 PASS po wyłączeniu dwóch znanych
testów LAB2 W2. Pełny pytest zatrzymuje się na brakującym imporcie
`kirsch_filter`. Repozytorium nadal zgłasza dotychczasowe problemy Ruff,
formatu i Pyright. Powyżej zapisano wyniki pierwotnego wdrożenia.

Po migracji na OpenCV w `L3-015` użytkownik zaakceptował `L3-003`
i odbiór LAB3. [Dokumentacja](../../docs/README.md)
