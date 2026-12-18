# Epiki i backlog — GUI checkpoint UX-02 / 2026-11-20

**Kanoniczne źródło:** `backlog/backlog.csv` (**85 ticketów**). `CHECKPOINT.md` zawiera ustalone decyzje, PDF-y LAB obowiązują nadrzędnie. Zadania `EXTRA-UX` **nie blokują** wydania LAB1–6, o ile funkcje PDF są spełnione.

## LAB1 — 26 zadań

| Ticket | Zakres | Priorytet | Zależności | Status |
|---|---|---|---|---|
| L1-001 | Baseline repo i testy | P0 | — | PARTIAL |
| L1-002 | Usuń print z histogramu i popraw menu | P0 | L1-001 | PARTIAL |
| L1-003 | Szkielet dark theme + menu | P1 | L1-001 | NOT_STARTED |
| L1-004 | Lista dokumentów i aktywny kontekst | P0 | L1-003 | NOT_STARTED |
| L1-005 | ImageCanvas fit/zoom/1:1 | P0 | L1-003 | NOT_STARTED |
| L1-006 | Pełnoekranowy podgląd | P0 | L1-005 | NOT_STARTED |
| L1-007 | Równoczesny podgląd wielu obrazów — minimum PDF | P0 | L1-001, L1-005 | NOT_STARTED |
| L1-008 | Regresja otwórz/zapisz/duplikuj | P0 | L1-001, L1-005 | PARTIAL |
| L1-009 | Ręczne liczniki szarości/RGB | P0 | L1-002 | PARTIAL |
| L1-010 | Statystyki histogramu | P0 | L1-009 | NOT_STARTED |
| L1-011 | Ręczny wykres QPainter | P0 | L1-009, L1-010 | NOT_STARTED |
| L1-012 | Histogram w kontekście dokumentu | P0 | L1-011, L1-008 | NOT_STARTED |
| L1-013 | QAbstractTableModel i przewijanie | P0 | L1-009 | PARTIAL |
| L1-014 | Edycja tablicy LUT | P0 | L1-013, L1-011 | NOT_STARTED |
| L1-015 | Kontrola okienkowa 1/10/50 | P0 | L1-013 | NOT_STARTED |
| L1-016 | Ręczne rozciąganie histogramu | P0 | L1-009, L1-023 | NOT_STARTED |
| L1-017 | Ręczna equalizacja selektywna | P0 | L1-009, L1-023 | NOT_STARTED |
| L1-018 | Negacja | P0 | L1-023 | NOT_STARTED |
| L1-019 | Powtórna kwantyzacja | P0 | L1-023 | NOT_STARTED |
| L1-020 | Progowanie binarne z histogramem | P0 | L1-012, L1-023 | NOT_STARTED |
| L1-021 | Progowanie odwrotne z zachowaniem szarości | P0 | L1-020 | NOT_STARTED |
| L1-022 | Własne obrazy testowe LAB1 | P0 | L1-011 | NOT_STARTED |
| L1-023 | OperationService i rejestr operacji | P0 | L1-008 | NOT_STARTED |
| L1-024 | QThread worker i obsługa błędów | P1 | L1-023 | NOT_STARTED |
| L1-026 | Dodatkowa LUT mapowania jasności p→q | P2 | L1-014, L1-023 | NOT_STARTED |
| L1-025 | Odbiór i tag LAB1 | P0 | L1-005, L1-006, L1-007, L1-008, L1-010, L1-011, L1-012, L1-014, L1-015, L1-016, L1-017, L1-018, L1-019, L1-020, L1-021, L1-022, L1-023 | NOT_STARTED |

## EXTRA-UX — zadania UX-02

| Ticket | Zakres | Priorytet | Zależności | Status |
|---|---|---|---|---|
| GUI-000 | Zamroź treść i tytuł O programie — test regresji | P0 | L1-001 | NOT_STARTED |
| GUI-001 | WindowManager — cykl życia i UUID | P1 | GUI-000, L1-004 | NOT_STARTED |
| GUI-002 | LauncherWindow — mały panel dokumentów | P1 | GUI-001, L1-008 | NOT_STARTED |
| GUI-003 | ImageWindow — osobne natywne okno na obraz | P1 | GUI-002, L1-005, L1-006, L1-007 | NOT_STARTED |
| GUI-004 | ToolWindow — niemodalne histogram, LUT i operacje | P1 | GUI-003, L1-012, L1-014 | NOT_STARTED |
| UX-001 | Układanie okien obok siebie/kaskadowo i synchronizacja zoom/pan | P2 | GUI-003, GUI-001, L1-005 | NOT_STARTED |

`GUI-000` chroni niezmienność „O programie”; `GUI-001..004` migrują do niezależnych systemowych okien, `UX-001` dodaje układanie i synchronizację. To docelowa wizja produktu, **nie obecna implementacja**.

## LAB2 — 15 zadań

| Ticket | Zakres | Priorytet | Zależności | Status |
|---|---|---|---|---|
| L2-001 | Operator picker 2–5 obrazów | P0 | L1-025 | NOT_STARTED |
| L2-002 | Manualne dodawanie 2–5 obrazów | P0 | L2-001, DEC-03 | NOT_STARTED |
| L2-003 | Dodawanie/mnożenie przez liczbę | P0 | L2-001, DEC-03 | NOT_STARTED |
| L2-004 | Różnica i różnica bezwzględna | P0 | L2-001, DEC-04 | NOT_STARTED |
| L2-005 | NOT/AND/OR/XOR | P0 | L2-001 | NOT_STARTED |
| L2-006 | Maska 0/1 ↔ 0/255 | P0 | L2-005 | NOT_STARTED |
| L2-007 | Moduł filtracji i 3 polityki brzegów (OpenCV dopuszczone) | P0 | L1-025 | NOT_STARTED |
| L2-008 | Trzy warianty wygładzania | P0 | L2-007 | NOT_STARTED |
| L2-009 | 3 maski Laplasjanu | P0 | L2-007, DEC-05 | NOT_STARTED |
| L2-010 | Sobel Gx/Gy | P0 | L2-007 | NOT_STARTED |
| L2-011 | 8 kierunkowych masek Kirscha | P0 | L2-007 | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L2-012 | Mediana 3/5/7/9 | P0 | L2-007 | NOT_STARTED |
| L2-013 | Canny (OpenCV dopuszczone) | P0 | L2-007 | NOT_STARTED |
| L2-014 | Własne obrazy testowe LAB2 | P0 | L2-002, L2-012 | NOT_STARTED |
| L2-015 | Odbiór i tag LAB2 | P0 | L2-002, L2-003, L2-004, L2-005, L2-006, L2-008, L2-009, L2-010, L2-011, L2-012, L2-013, L2-014 | NOT_STARTED |

## LAB3 — 15 ticketów

[Szczegółowy plan LAB3](lab-03.md) · [Plan menu i odbioru](README.md) · [Refaktoryzacja OpenCV](opencv-refactor.md)

| Ticket | Zakres | Priorytet | Zależności | Status |
|---|---|---|---|---|
| L3-001 | Rozciąganie i bezpośrednia akcja w menu | P0 | — | ACCEPTED |
| L3-002 | Progowanie dwoma progami | P0 | — | ACCEPTED |
| L3-003 | Otsu | P0 | — | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L3-004 | Adaptacyjne progowanie | P0 | L2-015 | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L3-005 | Kontrakt GraphCut i rozstrzygnięcie DEC-06 | P0 | L2-015 | NOT_STARTED |
| L3-006 | Algorytm segmentacji grafowej według DEC-06 | P0 | L3-005 | NOT_STARTED |
| L3-007 | GraphCut w oknie obrazu | P0 | L3-006, L1-024 | NOT_STARTED |
| L3-008 | Maski krzyż i prostokąt 5×5 | P0 | — | ACCEPTED |
| L3-009 | Erozja i dylacja | P0 | L3-008 | ACCEPTED |
| L3-010 | Otwarcie i zamknięcie | P0 | L3-008 | ACCEPTED |
| L3-011 | Szkieletyzacja | P0 | L2-015 | NOT_STARTED |
| L3-012 | Obrazy testowe i maski wzorcowe LAB3 | P0 | L3-001, L3-002, L3-003, L3-004, L3-007, L3-009, L3-010, L3-011 | NOT_STARTED |
| L3-013 | Odbiór i tag LAB3 | P0 | L3-001, L3-002, L3-003, L3-004, L3-007, L3-010, L3-011, L3-012 | NOT_STARTED |
| L3-014 | Dwa progi przez OpenCV | P1 | L3-002 | ACCEPTED |
| L3-015 | Otsu przez OpenCV | P1 | L3-003, L3-014 | ACCEPTED |

## LAB4 — 9 zadań

[Szczegółowy plan LAB4](lab-04.md) · [Plan menu i odbioru](README.md)

| Ticket | Zakres | Priorytet | Zależności | Status |
|---|---|---|---|---|
| L4-001 | Wybór obiektu binarnego | P0 | L3-013, DEC-07 | NOT_STARTED |
| L4-002 | Momenty geometryczne | P0 | L4-001, DEC-07 | NOT_STARTED |
| L4-003 | Pole i obwód | P0 | L4-001, DEC-07 | NOT_STARTED |
| L4-004 | Współczynniki kształtu i tabela wyników | P0 | L4-002, L4-003 | NOT_STARTED |
| L4-005 | Tekstowy eksport do Excela | P0 | L4-004 | NOT_STARTED |
| L4-006 | Znaki i figury binarne | P0 | L4-004 | NOT_STARTED |
| L4-007 | Algorytm zaawansowany z LAB4 Z2 | P0 | L3-013, DEC-08 | NOT_STARTED |
| L4-008 | Narzędzie i wynik LAB4 Z2 | P0 | L4-007 | NOT_STARTED |
| L4-009 | Odbiór i tag LAB4 | P0 | L4-005, L4-006, L4-008 | NOT_STARTED |

## LAB5 — 6 zadań

| Ticket | Zakres | Priorytet | Zależności | Status |
|---|---|---|---|---|
| L5-001 | Scenariusze wzajemnych testów | P0 | L4-009 | NOT_STARTED |
| L5-002 | Błędy i poprawki | P0 | L5-001 | NOT_STARTED |
| L5-003 | Odporność na błędy | P0 | L5-002 | NOT_STARTED |
| L5-004 | Opis menu i instrukcja użytkownika | P0 | L4-009 | NOT_STARTED |
| L5-005 | Prezentacja z kryteriami 10 pkt | P0 | L5-004 | NOT_STARTED |
| L5-006 | Tag v0.5.0 QA | P0 | L5-002, L5-003, L5-004, L5-005 | NOT_STARTED |

## LAB6 — 6 zadań

| Ticket | Zakres | Priorytet | Zależności | Status |
|---|---|---|---|---|
| L6-001 | Zbadaj pakowanie Python/PySide6/Windows | P0 | L5-006 | NOT_STARTED |
| L6-002 | Zbuduj artefakt wykonywalny | P0 | L6-001 | NOT_STARTED |
| L6-003 | Finalna dokumentacja użytkownika | P0 | L5-004 | NOT_STARTED |
| L6-004 | Dokumentacja techniczna i algorytmów | P0 | L5-006 | NOT_STARTED |
| L6-005 | Checklista przekazania Teams | P0 | L6-002, L6-003, L6-004 | NOT_STARTED |
| L6-006 | Finalne v1.0.0 i przekazanie | P0 | L6-005 | NOT_STARTED |
