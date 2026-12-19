# LAB4 zadanie 2. Detekcja prostych Hougha

## Goal

`Lab 4 → Detekcja prostych (Hough)…` otwiera okno z jednym parametrem.
Wynik pokazuje wykryte proste wraz z krawędziami, w osobnym oknie obrazu.

## Course requirements

`docs/requirements/lab-04.md` Z2 i PDF LAB4, strona 1. Użytkownik
wybrał detekcję Hougha w `DEC-08`.

## Constraints

OpenCV jest dopuszczone na LAB4 według `DEC-10`. Operacja działa na
kopii źródła i zachowuje jego wymiary oraz format kanałów. Rozpoznaje
obrazy `uint8` w szarości, RGB i RGBA.

## Current state

Menu LAB4 ma pomiar cech. Canny, worker i tworzenie nowych obrazów
wynikowych są już dostępne.

## Design

`algorithms/hough.py` przygotowuje szarość, wywołuje Canny oraz standardową
transformatę Hougha i rysuje wynik. Okno parametrów udostępnia minimalną
liczbę głosów. WindowManager wiąże pracę z UUID źródła i rejestruje
wynik w istniejącym OperationService.

## Implementation steps

1. Dodać standardową detekcję i wyświetlanie prostych.
2. Udostępnić akcję LAB4 z jednym parametrem i komunikatem o wyniku.
3. Przygotować wzorzec linii i opis pokazu.

## Tests and verification

Sprawdzić położenie prostych poziomej, pionowej i skośnej, próg głosów,
pustą mapę, typy obrazów, brak modyfikacji wejścia i przebieg okna.

## Progress

- [x] Algorytm i testy
- [x] Akcja w menu i test GUI
- [x] Scenariusz i weryfikacja

## Decisions / deviations

Przygotowanie krawędzi Canny odbywa się w tej samej akcji. Próg Hougha
oznacza co najmniej tyle głosów. Na wyniku krawędzie Canny są szare,
a wykryte proste białe.

## Result

Wzorzec daje sześć prostych przy 100 głosach i zero przy 400.
Przeszło 21 testów natywnego GUI Windows oraz 292 testy regresji Qt
offscreen po pominięciu dwóch plików W2. Pełny pytest zgłasza
wcześniejszy błąd importu `sharpen_filter` w LAB2. Pełne kontrole
Ruff i Pyright zgłaszają wcześniejsze problemy repozytorium.
[Scenariusz pokazu](../../docs/LAB4_ZADANIE_2_POKAZ.md)
