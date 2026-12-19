# L3-001 — rozciąganie histogramu w zadanym zakresie

## Goal

Akcja `Lab 3 / Rozciąganie histogramu…` otwiera cztery pola zakresu.
Poprawne parametry tworzą osobny obraz, na którym można obejrzeć histogram
i zapisać piksele wyniku.

## Course requirements

[LAB3 zad. 1](../../docs/Lab3_APOZ2026_2027.pdf), str. 1,
[L3-001](../../docs/requirements/lab-03.md#backlog-implementacyjny)
i [warunki odbioru](../../backlog/lab-03.md).

## Constraints

Rozciąganie korzysta z istniejącego kodu punktowego i ręcznej LUT. Ścieżka LAB1
korzysta ze swojego dotychczasowego trybu parametrów. Akcja wiąże się z UUID
okna źródłowego, a wynik ma niezależne okno systemowe.

## Current state

`stretch_linear` przyjmuje cztery granice, a okno `Przekształcenia` umożliwia
wyłączenie automatycznego zakresu. Trzy dotychczasowe testy jednostkowe
rozciągania przechodzą.

## Design

`ImageWindow` udostępnia akcję, `WindowManager` otwiera tryb ręcznego
rozciągania w istniejącej klasie `OperationsWindow`, a worker obsługuje
dotychczasową operację punktową. Tryb ręczny ma osobny klucz narzędzia
w `WindowManager`, aby jednoczesne otwarcie parametrów LAB1 i LAB3
nie zmieniało wartości drugiego formularza.

## Implementation steps

1. Dodać akcję i otworzyć bezpośrednio formularz zakresu dla źródła.
2. Wyświetlić walidację dla `p1 < p2` i `q3 < q4` przed wykonaniem.
3. Sprawdzić piksele, źródło, histogramy i zapis w ścieżce integracyjnej.
4. Zapisać wyniki w backlogu i checkpointcie.

## Tests and verification

Sprawdzić istniejące testy algorytmu, otwarcie formularza, poprawienie błędnej
kolejności granic, przełączenie aktywnego obrazu, zapis i ponowne odczytanie
wyniku. Uruchomić kontrole repozytorium i odnotować status ręcznego odbioru GUI.

## Progress

- [x] Potwierdzono wymaganie PDF i istniejącą ścieżkę operacji.
- [x] Akcja i walidacja w formularzu.
- [x] Test ścieżki i aktualizacja statusu.
- [x] Akceptacja zadania przez użytkownika.

## Decisions / deviations

Użytkownik polecił rozpocząć L3-001 przy otwartym odbiorze LAB2. Granice zakresu
LAB3 są podawane ręcznie i każda para ma dodatnią szerokość.

## Result

Wdrożono akcję `Lab 3 / Rozciąganie histogramu…`, cztery pola zakresu oraz
walidację przed startem obliczeń. Testy celowane na Windows z Qt offscreen
dały 54 PASS. Regresja z pominięciem dwóch znanych testów LAB2 W2 dała 170 PASS.
Pełny pytest zatrzymuje się podczas kolekcji na brakującym imporcie
`kirsch_filter`. Kontrole Ruff i formatowania dla `operations_window.py`
i `test_lab3_ui.py` przeszły. Całe repo ma dotychczasowe zgłoszenia Ruff,
formatu i Pyright. Status `ACCEPTED` na podstawie akceptacji użytkownika.
Scenariusz ręczny na pulpicie Windows zapisano w backlogu do regresji.
