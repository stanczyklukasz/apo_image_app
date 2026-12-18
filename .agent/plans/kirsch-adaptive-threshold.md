# Kirsch i L3-004

## Goal

Filtr Kirscha jest dostępny przez istniejący wybór kierunku w LAB2.
`Lab 3 → Progowanie adaptacyjne…` otwiera krótki formularz i tworzy maskę
w osobnym oknie.

## Course requirements

`docs/requirements/lab-02.md` Z3 wymaga ośmiu kierunków Kirscha oraz trzech
reguł brzegowych. `docs/requirements/lab-03.md` Z2 wymaga progowania
adaptacyjnego. W3, str. 6, wskazuje `adaptiveThreshold` ze średnią i Gaussem.
Oba zadania dopuszczają OpenCV zgodnie z DEC-10.

## Constraints

Wejście to szarość `uint8`. Obie funkcje zwracają osobny obraz `uint8`
w rozmiarze źródła. Progowanie daje maskę 0/255. Parametry i akcje są
związane z dokumentem źródłowym.

## Current state

LAB2 używa masek Kirscha przez ogólny splot. Brakuje jawnej funkcji
`kirsch_filter`. Testy W2 oczekują również odrębnych interfejsów
wygładzania, wyostrzania i Sobela oraz szerszej zmiany selektora operacji.
W LAB3 jest moduł segmentacji i ścieżka workera dla dwóch progów i Otsu.

## Design

`kirsch_filter` w `filters.py` wybiera istniejącą maskę i używa
`convolution` z `cv2.filter2D`. `segmentation.py` waliduje parametry
i wykonuje `cv2.adaptiveThreshold`. Niemodalny dialog przekazuje metodę,
rozmiar okna, C i polaryzację do `WindowManager`.

## Implementation steps

1. Dodać funkcję Kirscha i wywołać ją z istniejącego selektora.
2. Dodać obie metody progowania i walidację.
3. Dodać akcję i dialog LAB3 oraz sprawdzić wynik z konkretnego okna obrazu.
4. Uruchomić regresję i zaktualizować backlog.

## Tests and verification

Sprawdzić kierunki i trzy strategie brzegowe Kirscha, małe maski dla obu
metod progowania, polaryzację, parametr C, brzeg i nierówne oświetlenie.
Test Qt sprawdza poprawne źródło, parametry i zapis PNG. Uruchomić również
kontrole całego repozytorium i smoke Windows.

## Progress

- [x] Kirsch
- [x] Progowanie adaptacyjne
- [x] Regresja i aktualizacja backlogu

## Decisions / deviations

Kirsch zachowuje moduł odpowiedzi i obcięcie do 0–255. Domyślne parametry
progowania to średnia, okno 11×11, C = 5, jasny obiekt.

## Result

Natywny smoke Windows i kontrakt `O programie` zaliczyły 17 testów.
Regresja Qt offscreen zaliczyła 228 testów po pominięciu dwóch plików W2.
W pełnej kolekcji pytest brakuje obecnie `sharpen_filter`. Statyczny
test W2 wymaga 17 pozycji selektora LAB2, który obecnie ma 15.
Ruff, format i Pyright dla nowych modułów progowania i testów przeszły.
Pełne kontrole wykazują wcześniejsze błędy.
[Checkpoint](../../CHECKPOINT.md#kirsch-i-l3-004--progowanie-adaptacyjne)
