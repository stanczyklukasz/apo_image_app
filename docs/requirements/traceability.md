# Macierz śledzenia wymagań (requirements traceability)

Stan w projekcie `feat_apo1` na podstawie kodu ze snapshotu 2026-11-20. `PARTIAL` nie oznacza zaliczonego zadania. **Po każdym PR zaktualizować status i dowody.**

| ID | PDF / punkty | Wymóg | Stan bazowy | Ticket(y) | Dowód odbioru |
|---|---|---|---|---|---|
| L1-1 | LAB1 z1 3 | I/O, duplikacja, wiele obrazów, fit/fullscreen/1:1 | PARTIAL | L1-004..L1-008;UX-001 (extra) | UI smoke 3 skale + 4 formaty + porównanie |
| L1-2 | LAB1 z2 1,5 | Ręczne LUT + edycja + przewijanie | PARTIAL | L1-009;L1-013..L1-015 | Edycja roboczej kopii, reset, 1/10/50, 256 poziomów, unit count; mapa p→q poza wymaganiem PDF |
| L1-3 | LAB1 z3 2,5 | Manual histogram + statystyki | NOT_STARTED | L1-010..L1-012 | Screenshot, wyliczenie przykładowej skali i mean/median/std |
| L1-4 | LAB1 z4 2 | Rozciąganie/equalizacja manualna | NOT_STARTED | L1-016;L1-017 | golden img i sprawdzenie zakazu cv2 |
| L1-5 | LAB1 z5 2 | Negacja/kwantyzacja/dwa progowania, dane testowe | NOT_STARTED | L1-018..L1-022 | 4 operacje z dialogami i histogramem |
| L2-1 | LAB2 z1 2 | Manual arytmetyka, 2–5 op., saturacja | NOT_STARTED | L2-001..L2-004 | macierze 2/3/5 i walidacja |
| L2-2 | LAB2 z2 1 | Bitwise logic + konwersja mask | NOT_STARTED | L2-005;L2-006 | ręczne bitwise + maska |
| L2-3 | LAB2 z3 5 | Wygładzanie/Laplace/Sobel/Kirsch/border | NOT_STARTED | L2-007..L2-011 | maske UI + test 3 brzegów |
| L2-4 | LAB2 z4 1 | Mediana 3/5/7/9 | NOT_STARTED | L2-012 | test 4 okien i 3 brzegów |
| L2-5 | LAB2 z5 0,5 | Canny | NOT_STARTED | L2-013 | jawna konfiguracja/test cv2.Canny dozwolone przez LAB2 |
| L3-1 | LAB3 z1 1 | p1/p2 → q3/q4 | NOT_STARTED | L3-001 | mapowanie 4 parametrów |
| L3-2 | LAB3 z2 4 | 2 progi/Otsu/adaptive/GraphCut | NOT_STARTED | L3-002..L3-007 | 4 demonstracje, w tym GraphCut |
| L3-3 | LAB3 z3 2 | 4 morfologie x 2 maski | NOT_STARTED | L3-008..L3-010 | 8 kombinacji |
| L3-4 | LAB3 z4 1 | Szkieletyzacja | NOT_STARTED | L3-011 | thin check + topologia |
| L4-1 | LAB4 z1 3 | momenty/obwód/cechy/eksport/figury | NOT_STARTED | L4-001..L4-006 | CSV + symbole |
| L4-2 | LAB4 z2 2 | Hough albo inpainting | NOT_STARTED | L4-007;L4-008 | Hough screenshot + wynik testów |
| L5-1 | LAB5 pkt1 | testy wzajemne max12 | NOT_STARTED | L5-001..L5-003 | protokół testów i poprawki |
| L5-2 | LAB5 pkt2-3 | prezentacja i opis | NOT_STARTED | L5-004;L5-005 | scenariusz + slajdy/film/dokument |
| L6-1 | LAB6 pkt1-2 | dokumentacja + źródło + exe + Teams | NOT_STARTED | L6-001..L6-006 | archiwum + instalacja test + potwierdzenie oddania |

## Stan i jego dowód

- `NOT_STARTED`: brak funkcji w aktualnym kodzie; `PARTIAL`: element istnieje, ale brak pełnego wymogu PDF; `IMPLEMENTED`: kod napisany; `TESTED`: ma testy i test GUI; `ACCEPTED`: całe zadanie sprawdzone i zaliczone wewnętrznie.
- W tej migawce `count_histogram()` działa w pętlach, ale ma `print(pixels)` w gałęzi RGB. `LutDialog` ma scroll, ale `NoEditTriggers`; w `main_window.py` akcje `tile/cascade` są zakomentowane; `ImageView` jest prostym `QScrollArea`.
- Test `pytest app/tests/test_histogram.py` wykonany w środowisku analizującym: 19 passed. Brak zainstalowanego PySide6 → nie potwierdzono działania GUI.
- Zaktualizuj kolumnę „Stan” po odbiorze PR/wydań; test obecności funkcji nie wystarcza.
