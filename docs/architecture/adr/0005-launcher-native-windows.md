# ADR-0005 — Launcher + niezależne okna systemowe

- **Data:** 2026-11-20
- **Status:** Accepted / target only (not implemented)
- **Decyzja:** UX-02

## Kontekst

Wcześniejszy checkpoint proponował jedno rozbudowane `QMainWindow` z tabami/dockami, `QSplitter` i widokiem single/compare/grid. Użytkownik wybrał zamiast tego prostą, modułową aplikację wielookienkową. LAB1 wymaga jednoczesnej prezentacji wielu obrazów, ale nie narzuca MDI ani konkretnego Qt widgetu.

## Decyzja

- Małe `LauncherWindow` jako centrum otwierania, listy obrazów i zarządzania oknami.
- Każdy obraz ma własne, natywne `ImageWindow` (`QMainWindow`, top-level) z menu i zoomem.
- Histogram, LUT i parametry operacji w niezależnych, **niemodalnych** `ToolWindow`.
- `WindowManager` śledzi okna, widoki, geometrie i grupy synchronizacji; `WorkspaceService` pozostaje źródłem prawdy o dokumentach.
- Porównywanie i siatka oznaczają układanie okien systemowych, a nie podział jednego okna. Synchronizacja zoom/pan jest dodatkowa i wyłączalna.
- Minimalistyczny dark `QPalette`, standardowe elementy PySide6, bez nowego UI frameworka.
- Dialog `O programie` ma **niemodyfikowalną treść i tytuł**, niezależnie od miejsca wywołania.

## Alternatywy odrzucone

- `QMdiArea` jako docelowe UI: technicznie wystarcza do wymaganej prezentacji wielu obrazów, lecz nie daje prawdziwych top-level okien.
- Pojedyncze okno z zakładkami i QSplitter: wygodne wewnętrznie, lecz bardziej złożone niż pożądana prostota. Nie realizować jako docelowego produktu.
- Frameless, niestandardowe okna: koszt obsługi Windows, focusu, skalowania i dwóch monitorów bez korzyści dydaktycznej.

## Konsekwencje

Plusy: naturalna praca na dwóch monitorach, prostszy model pojedynczego image view, równoczesny podgląd histogramu/obrazu, łatwiejsze dodawanie małych modułów. Minusy: większa złożoność cyklu życia wielu `QWidget`, focusu i aktywnego dokumentu, konieczność WindowManager i testów zamykania.

## Strategia wdrożenia

Bez big-bang: najpierw formalne wymogi LAB1 na istniejącym GUI (o ile spełnione), a następnie GUI-000, GUI-001..004 i UX-001. Migracja nie zmienia zakresu laboratorium i nie uprawnia do stwierdzenia, że GUI już działa. Patrz: `docs/releases/release-plan.md`.
