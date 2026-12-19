## [Unreleased] - Lab 3: morfologia OpenCV na polecenie użytkownika

- Zastąpiono ręczne pętle przez `cv2.getStructuringElement`, `cv2.erode` i `cv2.dilate`.
- Zachowano API, elementy 5x5, neutralny brzeg, kodowanie masek i niezależny wynik.
- Testy korzystają z niezależnego ręcznego wzorca; wyjątek ograniczono do LAB3 zad.3.

## [Unreleased] - Lab 3: morfologia, zadanie 3 (2026-11-21)

- Menu `Segmentacja / Morfologia…` w oknie obrazu i modalny dialog parametrów.
- Ręczne erozja, dylacja, otwarcie i zamknięcie z elementem 5x5 krzyż/prostokąt.
- Obsługa szarości uint8 i masek binarnych, podgląd elementu, obliczenia w tle,
  wynik w nowym dokumencie i zachowanie źródła.
- Testy macierzowe, wzorzec OpenCV wyłącznie w testach i integracja modalnego GUI.
- Pozostałe zadania LAB3 i formalny odbiór wydań nadal oczekują.

## [Unreleased] - LAB2: ukrycie pustej sekcji parametrów

- Ukryto całą ramkę `Parametry` dla operacji bez dodatkowych ustawień, usunięto informację `Brak dodatkowych parametrów`.
- Zachowano stały nagłówek, część przewijaną i stopkę narzędzia oraz wybór dodatkowych obrazów.
- Uzupełniono testy GUI (do uruchomienia z PySide6 na Windows) i checklistę formalnego odbioru LAB 1-2.
- Testy bez GUI: 66 PASS; algorytmy i `O programie` bez zmian; `v0.2.0` nadal bez formalnego zatwierdzenia.

# Changelog — APO Studio

## [Unreleased] — LAB1_NATIVE / UX-03 (niezatwierdzone GUI Windows)

- Uproszczono launcher do otwierania, listy dokumentów i menu `Plik/Okna/O programie`; zduplikowane przyciski narzędzi usunięto.
- Przekształcenia obrazu mają funkcjonalne nazwy w menu ImageWindow; skrót wybiera odpowiednią operację w istniejącym oknie.
- RGB: po jednym natywnym oknie histogramu na R, G, B; RGBA: dodatkowe okno A, ręczne zliczanie/statystyki/rysowanie `QPainter`.
- **Bez zmian**: `HistogramWindow` (próg dla szarości), `LutDialog`, tekst/tytuł „O programie”.
- Własne testy bez Qt: 47 PASS; kompilacja PASS. Testy GUI Windows nadal NOT_RUN; v0.1.0 niezatwierdzone.

## [Unreleased] — LAB1_NATIVE (implementacja bez QA Windows)

- Zmieniono bootstrap MDI na launcher i systemowe okna obrazów, WindowManager, niemodalne narzędzia.
- Dodano manualny histogram `QPainter`, statystyki, edytowalną tabelę LUT, ręczne operacje LAB1, obrazy testowe i worker.
- Dodano zoom/fit/fullscreen i układanie oraz synchronizację niezależnych okien.
- 44 testy nie-GUI PASS; `compileall` PASS; PySide6/GUI Windows NOT_RUN.
- „O programie” zachowane; **v0.1.0 NIEZATWIERDZONE**.

## [Unreleased] — checkpoint UX-02, 2026-11-20 (TYLKO DOKUMENTACJA)

- Przyjęto docelowy interfejs: mały launcher + samodzielne okna systemowe obrazów i narzędzi + WindowManager (ADR-0005).
- Zastąpiono wcześniejszy plan jednego dużego QSplitter/dock workspace; obecny MDI pozostaje przejściowy.
- Wprowadzono bezwzględną ochronę tytułu i tekstu „O programie” (ABOUT-01; `docs/engineering/about-dialog-immutable.md`).
- Podzielono migrację na małe GUI-000..004 i UX-001; nie blokują PDF release LAB1.
- **Bez zmian w produkcyjnym Pythonie, bez stwierdzenia wykonania funkcji.**

## [Unreleased] — dokumentacja planu 2026-11-20

- Ustalono nadrzędność PDF LAB1–6 i rygor ręcznych algorytmów.
- Dodano docelową architekturę, UX, macierz wymagań i backlog.
- Wszelkie poniższe releasy są **planowane**, nie istnieją jako artefakty aplikacji.

## [v0.1.0] — PLANOWANE (LAB1)
- Pełny zakres LAB1; ręczny wykres; histogram/LUT/stats, praca na obrazach.

## [v0.2.0] — PLANOWANE (LAB2)
- Arytmetyka, logika, konwolucja, median, Kirsch, Sobel, Canny.

## [v0.3.0] — PLANOWANE (LAB3)
- Segmentacja + GraphCut, morfologia i szkieletyzacja.

## [v0.4.0] — PLANOWANE (LAB4)
- Cechy obiektu, eksport CSV, Hough **lub** inpainting (decyzja otwarta).

## [v0.5.0] — PLANOWANE (LAB5)
- Testy wzajemne, naprawy, dokumentacja, prezentacja.

## [v1.0.0] — PLANOWANE (LAB6)
- Wydanie końcowe, build wykonywalny, przekazanie.


## LAB2 preview — 2026-11-20 (NOT RELEASED)

- Manualne operacje punktowe arytmetyczne dla 2–5 obrazów, różnica i abs różnica.
- NOT/AND/OR/XOR, konwersja masek 0/1↔0/255.
- Maska uśredniająca/ważona/Gauss, Laplasjan x3, Sobel x/y, Kirsch x8 i gradient Sobela.
- Trzy polityki brzegów dla filtracji i mediany; mediana 3/5/7/9 i Canny.
- Niemodalne narzędzie LAB2 ze wskazywaniem innych obrazów i podglądem maski, nowy wynik jako niezależny dokument.
- Dodatkowe testy oraz własne obrazy demonstracyjne.
- Pełne GUI QA/ruff/pyright na Windows pozostaje otwarte. Nie utworzono tagu `v0.2.0`.
