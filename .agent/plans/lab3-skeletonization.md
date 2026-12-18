# L3-011 — szkieletyzacja Zhanga–Suena

## Goal

`Lab 3 → Szkieletyzacja` tworzy szkielet maski binarnej w osobnym oknie
bez dodatkowych parametrów.

## Course requirements

`docs/requirements/lab-03.md` Z4 wymaga szkieletyzacji obiektu na mapie
binarnej. Wykład W2 na str. 13–14 omawia pocienianie i wymienia
implementację Zhanga–Suena. Dokładne warunki dwóch faz podaje
[publikacja Zhanga i Suena](https://teaching.vda.univie.ac.at/ipa/18w/Lab3/Zhan-Suen_algorithm.pdf).

## Constraints

Wejście to niepusta maska 2D `uint8` w jednym kodowaniu 0/1 lub 0/255.
Wynik ma wymiary, typ i kodowanie źródła. Obliczenia działają w workerze
na kopii. Operacja jest dostępna z menu konkretnego okna obrazu.

## Current state

LAB3 tworzy maski przez progowanie i GrabCut. Gotowe
`cv2.ximgproc.thinning` jest niedostępne w bieżącym pakiecie.
`WindowManager.run_algorithm` obsługuje operacje o kształcie źródła.

## Design

`apo.algorithms.skeleton` normalizuje maskę i dodaje ramkę tła.
Dwie fazy jawnie sprawdzają osiem sąsiadów i stosują usunięcia grupowo.
Zbiór punktów brzegowych jest aktualizowany wokół usuniętych pikseli,
dzięki czemu kolejne iteracje odwiedzają brzegi obiektu.

## Implementation steps

1. Dodać walidację, normalizację i dwufazowy algorytm.
2. Sprawdzić małe obiekty, otwory, rozwidlenia i figury na brzegu.
3. Powiązać akcję z menu obrazu, workerem i zapisem wyniku.
4. Uruchomić regresję i odnotować wyniki w backlogu.

## Tests and verification

Testy znanych masek sprawdzają wynik, kodowanie, idempotencję, spójność,
otwór i brak mutacji. Test Qt sprawdza poprawne okno źródłowe, komunikat
przy szarościach spoza maski i zapis PNG. Uruchomić kontrole repozytorium
oraz automatyczny smoke natywnych okien Windows.

## Progress

- [x] Algorytm i testy
- [x] Menu i zapis
- [x] Regresja i dokumentacja

## Decisions / deviations

Izolowany blok 2×2 może zniknąć w standardowym przejściu równoległym.
Zachowujemy jego lewy górny piksel jako deterministycznego reprezentanta.
Tło poza obrazem ma wartość 0.

## Result

Automatyczny smoke Windows zaliczył 19 testów, a regresja Qt offscreen
zaliczyła 255 testów z pominięciem dwóch istniejących plików W2.
Próba 65 536 masek 4×4 potwierdziła zachowanie liczby składowych i otworów
oraz idempotencję. Pełny pytest zatrzymuje się na istniejącym braku
`sharpen_filter` w LAB2. Użytkownik zaakceptował `L3-011`.
[Opis](../../backlog/lab-03.md#l3-011--szkielet-z-maski-binarnej)
