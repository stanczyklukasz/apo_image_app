# Epiki i backlog — checkpoint 2026-11-20

Główna lista: `backlog/backlog.csv` (76 ticketów). `CHECKPOINT.md` i `docs/decisions/decision-log.md` to zatwierdzone decyzje. **Źródłem wymagań jest PDF konkretnego LAB.**

Zadania EXTRA nie blokują wydania. Zamknięcie LAB N wymaga zaakceptowania wszystkich obowiązków PDF i wyników testów, nie tylko odhaczenia ticketów.

## LAB1 — 27 zadań

| Ticket | Zakres | Rozmiar | Priorytet | Zależności |
|---|---|---|---|---|
| L1-001 | Baseline repo i testy | S | P0 | — |
| L1-002 | Usuń print z histogramu i popraw menu | S | P0 | L1-001 |
| L1-003 | Szkielet dark theme + menu | M | P1 | L1-001 |
| L1-004 | Lista dokumentów i aktywny kontekst | M | P0 | L1-003 |
| L1-005 | ImageCanvas fit/zoom/1:1 | L | P0 | L1-003 |
| L1-006 | Pełnoekranowy podgląd | M | P0 | L1-005 |
| L1-007 | Równoczesny podgląd wielu obrazów — minimum PDF | L | P0 | L1-001, L1-005 |
| L1-008 | Regresja otwórz/zapisz/duplikuj | M | P0 | L1-001, L1-005 |
| L1-009 | Ręczne liczniki szarości/RGB | S | P0 | L1-002 |
| L1-010 | Statystyki histogramu | M | P0 | L1-009 |
| L1-011 | Ręczny wykres QPainter | L | P0 | L1-009, L1-010 |
| L1-012 | Histogram w kontekście dokumentu | M | P0 | L1-011, L1-008 |
| L1-013 | QAbstractTableModel i przewijanie | M | P0 | L1-009 |
| L1-014 | Edycja tablicy LUT | M | P0 | L1-013, L1-011 |
| L1-015 | Kontrola okienkowa 1/10/50 | S | P0 | L1-013 |
| L1-016 | Ręczne rozciąganie histogramu | M | P0 | L1-009, L1-023 |
| L1-017 | Ręczna equalizacja selektywna | M | P0 | L1-009, L1-023 |
| L1-018 | Negacja | S | P0 | L1-023 |
| L1-019 | Powtórna kwantyzacja | M | P0 | L1-023 |
| L1-020 | Progowanie binarne z histogramem | M | P0 | L1-012, L1-023 |
| L1-021 | Progowanie odwrotne z zachowaniem szarości | M | P0 | L1-020 |
| L1-022 | Własne obrazy testowe LAB1 | M | P0 | L1-011 |
| L1-023 | OperationService i rejestr operacji | L | P0 | L1-008 |
| L1-024 | QThread worker i obsługa błędów | M | P1 | L1-023 |
| L1-026 | Dodatkowa LUT mapowania jasności p→q | M | P2 | L1-014, L1-023 |
| UX-001 | Docelowe widoki single/compare/grid i synchronizacja | L | P2 | L1-007, L1-005 |
| L1-025 | Odbiór i tag LAB1 | L | P0 | L1-005, L1-006, L1-007, L1-008, L1-010, L1-011, L1-012, L1-014, L1-015, L1-016, L1-017, L1-018, L1-019, L1-020, L1-021, L1-022, L1-023 |

**Brama wydania:** zrealizowane, przetestowane i odebrane wszystkie obowiązkowe wymagania z PDF; dodatkowy backlog nie blokuje.

## LAB2 — 15 zadań

| Ticket | Zakres | Rozmiar | Priorytet | Zależności |
|---|---|---|---|---|
| L2-001 | Operator picker 2–5 obrazów | M | P0 | L1-025 |
| L2-002 | Manualne dodawanie 2–5 obrazów | L | P0 | L2-001, DEC-03 |
| L2-003 | Dodawanie/mnożenie przez liczbę | M | P0 | L2-001, DEC-03 |
| L2-004 | Różnica i różnica bezwzględna | M | P0 | L2-001, DEC-04 |
| L2-005 | NOT/AND/OR/XOR | M | P0 | L2-001 |
| L2-006 | Maska 0/1 ↔ 0/255 | S | P0 | L2-005 |
| L2-007 | Moduł filtracji i 3 polityki brzegów (OpenCV dopuszczone) | L | P0 | L1-025 |
| L2-008 | Trzy warianty wygładzania | M | P0 | L2-007 |
| L2-009 | 3 maski Laplasjanu | M | P0 | L2-007, DEC-05 |
| L2-010 | Sobel Gx/Gy | M | P0 | L2-007 |
| L2-011 | 8 kierunkowych masek Kirscha | L | P0 | L2-007 |
| L2-012 | Mediana 3/5/7/9 | L | P0 | L2-007 |
| L2-013 | Canny (OpenCV dopuszczone) | M | P0 | L2-007 |
| L2-014 | Własne obrazy testowe LAB2 | M | P0 | L2-002, L2-012 |
| L2-015 | Odbiór i tag LAB2 | L | P0 | L2-002, L2-003, L2-004, L2-005, L2-006, L2-008, L2-009, L2-010, L2-011, L2-012, L2-013, L2-014 |

**Brama wydania:** zrealizowane, przetestowane i odebrane wszystkie obowiązkowe wymagania z PDF; dodatkowy backlog nie blokuje.

## LAB3 — 13 zadań

| Ticket | Zakres | Rozmiar | Priorytet | Zależności |
|---|---|---|---|---|
| L3-001 | Przekształcenie p1-p2 → q3-q4 | M | P0 | L2-015 |
| L3-002 | Progowanie w dwóch progach | M | P0 | L3-001 |
| L3-003 | Otsu | L | P0 | L1-009, L2-015 |
| L3-004 | Adaptacyjne progowanie | L | P0 | L2-007 |
| L3-005 | Specyfikacja segmentacji grafowej | L | P0 | DEC-06, L2-015 |
| L3-006 | Ręczny solver min-cut/max-flow | XL | P0 | L3-005 |
| L3-007 | GraphCut GUI/ROI/seed + wynik | XL | P0 | L3-006, L1-024 |
| L3-008 | Maski krzyż i prostokąt 5×5 | S | P0 | L2-015 |
| L3-009 | Erozja i dylacja | L | P0 | L3-008 |
| L3-010 | Otwarcie i zamknięcie | M | P0 | L3-009 |
| L3-011 | Szkieletyzacja | XL | P0 | L3-009 |
| L3-012 | Obrazy testowe LAB3 | M | P0 | L3-007, L3-011 |
| L3-013 | Odbiór i tag LAB3 | L | P0 | L3-001, L3-002, L3-003, L3-004, L3-007, L3-010, L3-011, L3-012 |

**Brama wydania:** zrealizowane, przetestowane i odebrane wszystkie obowiązkowe wymagania z PDF; dodatkowy backlog nie blokuje.

## LAB4 — 9 zadań

| Ticket | Zakres | Rozmiar | Priorytet | Zależności |
|---|---|---|---|---|
| L4-001 | Wybór pojedynczego obiektu binarnego | L | P0 | L3-013 |
| L4-002 | Momenty surowe i centralne | M | P0 | L4-001, DEC-07 |
| L4-003 | Pole i obwód | M | P0 | L4-001, DEC-07 |
| L4-004 | 4 współczynniki kształtu | L | P0 | L4-002, L4-003 |
| L4-005 | Tekstowy eksport do Excela | M | P0 | L4-004 |
| L4-006 | Znaki i figury binarne | M | P0 | L4-004 |
| L4-007 | Ręczny Hough linii | XL | P0 | L3-013 |
| L4-008 | Panel parametrów i nakładka wyniku | M | P0 | L4-007 |
| L4-009 | Odbiór i tag LAB4 | L | P0 | L4-005, L4-006, L4-008 |

**Brama wydania:** zrealizowane, przetestowane i odebrane wszystkie obowiązkowe wymagania z PDF; dodatkowy backlog nie blokuje.

## LAB5 — 6 zadań

| Ticket | Zakres | Rozmiar | Priorytet | Zależności |
|---|---|---|---|---|
| L5-001 | Scenariusze wzajemnych testów | M | P0 | L4-009 |
| L5-002 | Błędy i poprawki | M | P0 | L5-001 |
| L5-003 | Odporność na błędy | L | P0 | L5-002 |
| L5-004 | Opis menu i instrukcja użytkownika | L | P0 | L4-009 |
| L5-005 | Prezentacja z kryteriami 10 pkt | M | P0 | L5-004 |
| L5-006 | Tag v0.5.0 QA | L | P0 | L5-002, L5-003, L5-004, L5-005 |

**Brama wydania:** zrealizowane, przetestowane i odebrane wszystkie obowiązkowe wymagania z PDF; dodatkowy backlog nie blokuje.

## LAB6 — 6 zadań

| Ticket | Zakres | Rozmiar | Priorytet | Zależności |
|---|---|---|---|---|
| L6-001 | Zbadaj pakowanie Python/PySide6/Windows | L | P0 | L5-006 |
| L6-002 | Zbuduj artefakt wykonywalny | L | P0 | L6-001 |
| L6-003 | Finalna dokumentacja użytkownika | L | P0 | L5-004 |
| L6-004 | Dokumentacja techniczna i algorytmów | L | P0 | L5-006 |
| L6-005 | Checklista przekazania Teams | M | P0 | L6-002, L6-003, L6-004 |
| L6-006 | Finalne v1.0.0 i przekazanie | M | P0 | L6-005 |

**Brama wydania:** zrealizowane, przetestowane i odebrane wszystkie obowiązkowe wymagania z PDF; dodatkowy backlog nie blokuje.

