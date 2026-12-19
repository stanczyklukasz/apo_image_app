# L3-014 i L3-015 — progowanie LAB3 przez OpenCV

## Goal

Akcje dwóch progów i Otsu w oknie obrazu korzystają z OpenCV. Zwracają nową
maskę i zachowują dotychczasową obsługę, w tym progi na histogramie, próg Otsu
w nazwie wyniku oraz zapis PNG.

## Course requirements

`docs/requirements/lab-03.md` Z2 wymaga dwóch progów i Otsu. `DEC-10` oraz
`docs/requirements/algorithm-policy.md` dopuszczają OpenCV w LAB3.

## Constraints

Wejście to niepusta szarość `uint8`, wyjście to niezależna maska `uint8`
0/255 o wymiarach źródła. Progi przedziału obowiązują włącznie i mogą być
równe. Ręczne operacje LAB1 i LAB2 zad. 1 zachowują własne moduły.

## Current state

Obie funkcje używają ręcznych algorytmów w `apo.algorithms.point`.
Akcje w `WindowManager` wywołują je w workerze i otwierają osobne dokumenty.

## Design

`apo.algorithms.segmentation` waliduje wejście i używa `cv2.inRange`
oraz `cv2.threshold` z `THRESH_BINARY | THRESH_OTSU`. `cv2.minMaxLoc`
wykrywa obraz jednolity. `WindowManager` importuje funkcje z nowego modułu.

## Implementation steps

1. Przenieść progowanie przedziałowe i sprawdzić maskę na granicach.
2. Przenieść Otsu i sprawdzić próg, obraz jednolity i remis.
3. Przetestować ścieżkę z menu obrazu oraz zapis i ponowny odczyt PNG.
4. Odnotować wynik w backlogu i checkpointcie.

## Tests and verification

Testy liczbowe obu algorytmów, regresja polityki ręcznych algorytmów,
kontrakt About i testy Qt obu akcji. Uruchomić też pytest, Ruff,
sprawdzenie formatu i Pyright dla repozytorium.

## Progress

- [x] L3-014
- [x] L3-015
- [x] Regresja i rejestr odbioru

## Decisions / deviations

W remisie obowiązuje optymalny próg wybrany przez OpenCV. Dla obrazu
jednolitego pozostaje próg równy jego jasności i czarna maska.
[Plan i uzasadnienie](../../backlog/opencv-refactor.md)

## Result

Obie zmiany są zamknięte technicznie. Natywny smoke Windows i kontrakt
About zaliczyły 8 testów, a regresja Qt offscreen zaliczyła 198 testów po
wyłączeniu dwóch plików W2. W pełnym pytest występuje istniejący błąd
kolekcji z brakiem `kirsch_filter`. Repozytorium nadal ma zastane
zgłoszenia Ruff, formatowania i Pyright.
[Wyniki porównania masek](../../backlog/opencv-refactor.md#wyniki-odbioru-l3-014-i-l3-015)
