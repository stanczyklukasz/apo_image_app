# Układ menu okien obrazów

## Goal

Przywrócić domyślne menu ogólne z poprzedniej wersji i umożliwić wybór układu
LAB w menu Widok każdego obrazu.

## Course requirements

`docs/requirements/lab-01.md` Z1–Z5 oraz sekcje „Zakres i kryteria odbioru”
w `lab-02.md`, `lab-03.md` i `lab-04.md` określają dostępne operacje.

## Constraints

Zachować powiązanie akcji z właściwym dokumentem, skróty, dostępność funkcji
dla różnych typów obrazów i osobne okna. Obowiązuje DEC-10 oraz kontrakt „O programie”.

## Current state

`ImageWindow` pokazuje grupy LAB 1–LAB 4. Poprzedni układ dostępny w Git
grupował polecenia w menu Analiza, Przekształcenia, Arytmetyka i filtry,
Segmentacja oraz Analiza kształtu.

## Design

`ImageWindow` układa akcje i obsługuje wybór w Widok → Układ menu.
`WindowManager` koordynuje wybór dla wszystkich otwartych i nowych okien.
Bootstrap przekazuje `QSettings` przez launcher.

## Implementation steps

1. Przywrócić menu ogólne i zachować układ LAB jako drugą opcję.
2. Przełączać układ we wszystkich obrazach i zapisywać wybór w preferencjach.
3. Uaktualnić instrukcję i przebudować EXE.

## Tests and verification

Sprawdzić oba układy, wybór między dwoma otwartymi oknami, dziedziczenie przez
nowe okno, ponowne uruchomienie z zapisanym wyborem i wywołanie narzędzi
na właściwych dokumentach. Uruchomić testy repozytorium i próbę EXE.

## Progress

- [x] Układy, synchronizacja i preferencje.
- [x] Dokumentacja i testy.
- [x] Wersja przenośna.

## Decisions / deviations

Przy braku zapisanej preferencji aplikacja wybiera menu ogólne.

## Result

Oba układy są dostępne w menu Widok każdego obrazu. Przeszło 330 testów,
w tym 28 uruchomionych osobno z natywnymi oknami Windows. Skróty histogramu
i LUT sprawdzono w obu układach oraz po ponownym przełączeniu. Ruff
i Pyright zgłaszają wcześniej występujące problemy w repozytorium.
Przebudowany `../../dist/17821_APO-Studio.exe` uruchomiono z osobnego katalogu
i otwarto cztery pliki próbne w formatach BMP, TIFF, PNG i JPEG.
