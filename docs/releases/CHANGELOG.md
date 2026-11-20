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
