# LAB4 zadanie 1 — pomiar i eksport cech

## Goal

`Lab 4 → Cechy obiektu…` pokazuje wszystkie cechy wybranego obiektu
i zapisuje widoczny pomiar jako CSV. Maski figur i instrukcja pozwalają
sprawdzić wyniki i pokazać funkcję prowadzącej.

## Course requirements

`docs/requirements/lab-04.md` Z1 wymaga momentów, pola, obwodu,
czterech współczynników, eksportu tekstowego i prób na znakach.

## Constraints

Pomiar korzysta z pikseli podświetlonych przez `L4-001`. Zmiana
zaznaczenia odświeża raport dla dokumentu źródłowego.

## Current state

Punktem wyjścia było niemodalne okno z wyborem obiektu, nakładką i liczbą
pikseli. Obecnie okno wyświetla wszystkie cechy i zapisuje bieżący pomiar.

## Design

Momentami i otoczką zajmuje się OpenCV. Pole i obwód mają geometrię
kwadratów pikseli. Worker oblicza raport, a tabela i CSV używają tych
samych wartości.

## Implementation steps

1. Obliczyć cechy i pokazać je w istniejącym oknie.
2. Dodać eksport i sprawdzić zgodność tabeli z plikiem.
3. Przygotować maski znaków oraz instrukcję testu i pokazu.

## Tests and verification

Sprawdzić prostokąt, piksel, otwór, figurę wklęsłą, znaki, tabelę,
zmianę wyboru i eksport.

## Progress

- [x] Pomiary
- [x] Tabela i CSV
- [x] Pliki demonstracyjne i regresja

## Decisions / deviations

`DEC-07` używa geometrii kwadratów pikseli dla pola, obwodu i otoczki.

## Result

Windows Qt zaliczył 20 testów. Regresja Qt offscreen zaliczyła 282 testy
po pominięciu dwóch istniejących plików W2. Testy obejmują wartości dla
sześciu masek z `resources/lab4/` oraz zapis CSV z okna cech. Import w
Excelu jest krokiem pokazu opisanego w `docs/LAB4_ZADANIE_1_POKAZ.md`.
