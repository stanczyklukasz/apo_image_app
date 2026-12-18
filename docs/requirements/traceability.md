# Macierz śledzenia wymagań (requirements traceability)

Stan bazowy `feat_apo1` przed implementacją LAB1_NATIVE (kolumna „Stan bazowy” pozostaje historyczna). `PARTIAL` nie oznacza zaliczonego zadania. **Po każdym PR zaktualizować status i dowody.**

| ID | PDF / punkty | Wymóg | Stan bazowy | Ticket(y) | Dowód odbioru |
|---|---|---|---|---|---|
| L1-1 | LAB1 z1 3 | I/O, duplikacja, wiele obrazów, fit/fullscreen/1:1 | PARTIAL | L1-004..L1-008 (w tym przejściowe MDI); GUI-000..004/UX-001 — docelowy UX, extra wobec PDF | UI smoke 3 skale + 4 formaty + porównanie |
| L1-2 | LAB1 z2 1,5 | Ręczne LUT + edycja + przewijanie | PARTIAL | L1-009;L1-013..L1-015 | Edycja roboczej kopii, reset, 1/10/50, 256 poziomów, unit count; mapa p→q poza wymaganiem PDF |
| L1-3 | LAB1 z3 2,5 | Manual histogram + statystyki | NOT_STARTED | L1-010..L1-012 | Screenshot, wyliczenie przykładowej skali i mean/median/std |
| L1-4 | LAB1 z4 2 | Rozciąganie/equalizacja manualna | NOT_STARTED | L1-016;L1-017 | golden img i sprawdzenie zakazu cv2 |
| L1-5 | LAB1 z5 2 | Negacja/kwantyzacja/dwa progowania, dane testowe | NOT_STARTED | L1-018..L1-022 | 4 operacje z dialogami i histogramem |
| L2-1 | LAB2 z1 2 | Manual arytmetyka, 2–5 op., saturacja | NOT_STARTED | L2-001..L2-004 | macierze 2/3/5, walidacja i test GUI Lena ×4 z różnicą ze znakiem |
| L2-2 | LAB2 z2 1 | Bitwise logic + konwersja mask | NOT_STARTED | L2-005;L2-006 | ręczne bitwise + maska |
| L2-3 | LAB2 z3 5 | Wygładzanie/Laplace/Sobel/Kirsch/border | NOT_STARTED | L2-007..L2-011 | testy W2, trzy strategie brzegów i cztery bezpośrednie akcje w menu |
| L2-4 | LAB2 z4 1 | Mediana 3/5/7/9 | NOT_STARTED | L2-012 | test 4 okien i 3 brzegów |
| L2-5 | LAB2 z5 0,5 | Canny | NOT_STARTED | L2-013 | jawna konfiguracja/test cv2.Canny dozwolone przez LAB2 |
| L3-1 | LAB3 z1 1 | p1/p2 → q3/q4 | ACCEPTED | L3-001 | mapowanie 4 parametrów |
| L3-2 | LAB3 z2 4 | 2 progi/Otsu/adaptive/GraphCut | ACCEPTED | L3-002..L3-007; L3-014..L3-015 | 4 segmentacje, w tym GrabCut |
| L3-3 | LAB3 z3 2 | 4 morfologie x 2 maski | ACCEPTED | L3-008..L3-010 | 8 kombinacji |
| L3-4 | LAB3 z4 1 | Szkieletyzacja | ACCEPTED | L3-011 | Spójność, otwór, blok 2×2 i osobna maska PNG |
| L4-1 | LAB4 z1 3 | momenty/obwód/cechy/eksport/figury | ACCEPTED | L4-001..L4-006 | Testy cech na sześciu maskach oraz test Qt wyboru i eksportu CSV |
| L4-2 | LAB4 z2 2 | Detekcja prostych Hougha według DEC-08 | TESTED | L4-007;L4-008 | Testy orientacji, progu i nowego obrazu z zapisem PNG |
| L5-1 | LAB5 pkt1 | testy wzajemne max12 | NOT_STARTED | L5-001..L5-003 | protokół testów i poprawki |
| L5-2 | LAB5 pkt2-3 | prezentacja i opis | NOT_STARTED | L5-004;L5-005 | scenariusz + slajdy/film/dokument |
| L6-1 | LAB6 pkt1-2 | dokumentacja + źródło + exe + Teams | NOT_STARTED | L6-001..L6-006 | archiwum + instalacja test + potwierdzenie oddania |

## Zależność wymagań od decyzji GUI

**Uwaga:** rodzaj okna Qt nie jest wymogiem laboratoryjnym. Docelowy wybór `UX-02` (launcher + oddzielne natywne okna) ma własne ticket GUI-000..004 i UX-001. LAB1 z1 może zostać odebrane na istniejącym MDI, jeżeli równoczesny widok obrazów i trzy tryby skalowania rzeczywiście działają. Wymóg ręcznego histogramu/edycji LUT nie ulega zmianie. `O programie` jest chronione przez `ABOUT-01`.

## Aktualny stan — LAB1_NATIVE (kod wykonany, GUI niezweryfikowane)

| Zadanie PDF | Kod | Testy bez GUI | GUI Windows | Odbiór |
|---|---|---|---|---|
| L1-1 | Launcher + ImageWindow + I/O, zoom, fullscreen, układanie | Testy GUI napisane | **NOT_RUN** | **NIE** |
| L1-2 | Manualna LUT + QTableView edycja + skoki 1/10/50 | Testy GUI napisane; count przetestowany | **NOT_RUN** | **NIE** |
| L1-3 | Manualny QPainter + statystyki | Testy statystyk i polityki PASS | **NOT_RUN** | **NIE** |
| L1-4 | Manualny stretch/equalize | Testy na macierzach PASS | **NOT_RUN** | **NIE** |
| L1-5 | Manualna negacja/kwantyzacja/progowanie + fixture | Testy na macierzach PASS | **NOT_RUN** | **NIE** |

Nie przedstawiaj napisania kodu jako pełnego zaliczenia zadania. GUI, QA Windows i kompletne `pytest` nadal są wymagane. Zobacz `IMPLEMENTATION_CHECKPOINT_LAB1_NATIVE.md`.



## Checkpoint implementacji LAB2 (20.11.2026)

Kod dla wszystkich pięciu zadań dodany w `algorithms/arithmetic.py`, `logic.py`, `filters.py` oraz `ui/lab2_window.py`; status **IMPLEMENTED_PENDING_WIN_GUI_QA**, nie ACCEPTED. Zobacz `docs/LAB2_IMPLEMENTATION_STATUS.md` i checklistę `docs/engineering/lab2-gui-smoke.md`. Status LAB1 funkcjonalnie zaakceptowany przez użytkownika, pełen GUI gate Windows nie wykonany.

## LAB3 zadanie 1 — rozciąganie w zadanym zakresie

`L3-001`: **ACCEPTED** przez użytkownika. Akcja w menu `Lab 3` otwiera
cztery pola zakresu ręcznego. Test integracyjny Qt offscreen sprawdza
walidację granic, mapowanie pikseli, histogramy źródła i wyniku oraz zapis
i ponowny odczyt PNG. [Zapis odbioru](../../backlog/lab-03.md).

## LAB3 zadanie 2 — progowanie dwoma progami

`L3-002`: **ACCEPTED** przez użytkownika. `L3-014` migruje algorytm do
`cv2.inRange`. Testy liczbowe sprawdzają wartości graniczne. Test
integracyjny Qt sprawdza działanie polecenia w menu, oznaczenie
przedziału na histogramie, dokument źródłowy i zapis maski PNG.
[Zapis odbioru](../../backlog/lab-03.md).

## LAB3 zadanie 2 — Otsu

`L3-003`: **ACCEPTED** przez użytkownika. W refaktorze `L3-015` Otsu
korzysta z `cv2.threshold` i podaje próg w nazwie wyniku. Testy liczbowe
sprawdzają wybór progu, remis i obrazy stałe. Test Qt sprawdza wyniki dla dwóch
obrazów oraz zapis i ponowny odczyt PNG. [Warunki odbioru](../../backlog/lab-03.md).

## LAB3 zadanie 2 — progowanie adaptacyjne

`L3-004`: **ACCEPTED** przez użytkownika. `cv2.adaptiveThreshold`
obsługuje średnią lokalną i Gaussa, dwie polaryzacje oraz nieparzyste
okno i parametr C. Testy liczbowe sprawdzają brzeg, małe maski i dwa
poziomy oświetlenia. Natywny test Qt sprawdza menu, walidację, źródło
i zapis PNG. [Warunki odbioru](../../backlog/lab-03.md#l3-004--próg-adaptacyjny)

## LAB3 zadanie 2 — segmentacja grafowa

Wariant GrabCut został przyjęty w `L3-005` zgodnie z DEC-06 i W3,
str. 13–14. `L3-006` i `L3-007` są **ACCEPTED** przez użytkownika po
testach algorytmu i automatycznym smoke natywnych okien Windows.
Odbiór obejmuje oba tryby inicjalizacji,
korektę znaczników oraz binarną maskę możliwą do zapisania.
[Warunki odbioru](../../backlog/lab-03.md#l3-005--kontrakt-graphcut)

## LAB3 zadanie 3 — wdrożenie i odbiór

L3-008..010: **ACCEPTED**. Użytkownik potwierdził odbiór przez prowadzącą.
Morfologia OpenCV (jawne polecenie użytkownika) w
`algorithms/morphology.py`, orkiestracja `application/morphology.py`, modalny
`ui/lab3_window.py` i menu ImageWindow. Testy małych macierzy i wszystkie 8
kombinacji operacja/element porównane z niezależnym ręcznym wzorcem w testach.
Integracja obejmuje menu, modalność, podgląd elementu, nowy wynik, anulowanie
i zamknięcie źródła przed odebraniem wyniku workera.
[Dokumentacja i dowody odbioru](../LAB3_MORFOLOGIA.md).

## LAB3 zadanie 4 — szkieletyzacja

`L3-011` jest **ACCEPTED** przez użytkownika. Realizuje obie fazy Zhanga–Suena, zachowuje kodowanie maski
i uruchamia się bez parametrów z menu okna obrazu. Testy liczbowe
sprawdzają zachowanie spójności, otworu i izolowanego bloku 2×2.
Natywny test Qt obejmuje walidację, nowy wynik i zapis PNG.
[Opis implementacji](../../backlog/lab-03.md#l3-011--szkielet-z-maski-binarnej)

## LAB4 zadanie 1 — wektor cech obiektu

Testy algorytmu porównują pole, obwód i cechy z wartościami kontrolnymi
dla piksela, prostokąta, figury wklęsłej, otworu i sześciu masek PNG.
Natywny test Qt przełącza składową, sprawdza podświetlenie i tabelę oraz
weryfikuje zapis z nagłówkami, kodowaniem i wartościami pomiaru.
Import w samym Excelu jest krokiem pokazu.
[Scenariusz i wartości kontrolne](../LAB4_ZADANIE_1_POKAZ.md)
