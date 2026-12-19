# Plan etapów i wydania per laboratorium

## Zmiana zaakceptowana przez użytkownika (LAB1 → LAB2)

Użytkownik uznał LAB1 za funkcjonalnie zakończony i wyraźnie polecił przejść do LAB2.
W praktyce stan LAB1 pozostał **formalnie zależny od Windows GUI QA**. Rozpoczęcie LAB2
jest **świadomym wyjątkiem** od twardej reguły bram release, a nie automatycznym
zalogowaniem tagu v0.1.0. LAB2 ma kod i testy algorytmów, ale wymaga swojego Windows QA
przed v0.2.0. Aktualne dane: [indeks dokumentacji](../README.md) i `docs/LAB2_IMPLEMENTATION_STATUS.md`.

## Zmiana zaakceptowana przez użytkownika (LAB3 → LAB4)

Użytkownik zamknął odbiór funkcjonalny LAB3 i polecił rozpocząć LAB4.
Materiały demonstracyjne LAB3 dostarczy prowadząca. Zamknięcie
`L3-013` odnotowano w backlogu. Tag `v0.3.0` pozostaje osobną
czynnością wydawniczą. [Protokół LAB5](../LAB5_PROTOKOL_TESTOW.md)

## Twarda reguła kolejności

Nie zaczynać funkcji LAB(N+1), dopóki LAB(N) nie spełnia wszystkich swoich wymogów. Wyjątkiem jest niewielkie zadanie infrastrukturalne nieimplementujące kolejnego laboratorium (np. naprawa CI), jeśli nie psuje bramy.

Wydania są **stabilne i demonstracyjne**: algorytm + UI + testy + dane demonstracyjne + changelog + tag. Nie wystarczy dodanie funkcji do menu.

| Wydanie | Cel | Gate |
|---|---|---|
| `v0.1.0` / LAB1 | Pełne zadania LAB1 1–5, manualny histogram i edytowalna LUT, wiele zdjęć i 3 wymagane skale; pełny polish UX nie blokuje | 11 pkt zakresu sprawdzonych, własne obrazy testowe, brak zakazanych procedur |
| `v0.2.0` / LAB2 | Arytmetyka manualna, logika/filtry/mediana/Canny z dozwolonym OpenCV w zad.2–5 | 9,5 pkt zakresu, zgodne wymiary operandów, Kirsch 8, 3 brzegi, regresja LAB1 |
| `v0.3.0` / LAB3 | Przekształcenie zakresu, 4 segmentacje w tym GrabCut według DEC-06, 4 morfologie, szkielet | 8 pkt zakresu, odbiór funkcjonalny LAB3, regresja 1–2 |
| `v0.4.0` / LAB4 | Cechy obiektów + eksport + Hough **lub** inpainting (wybór otwarty) | 5 pkt zakresu, figury znaków, regresja 1–3 |
| `v0.5.0` / LAB5 | Peer QA, prezentacja, opisy i komplet testów | Raport testów wzajemnych, brak blockerów, rubryka 10/25/15 |
| `v1.0.0` / LAB6 | Release finalny, EXE, źródła, dokumentacja, materiały demonstracyjne | Przetestowane uruchomienie i komplet do Teams |

## Podetapy w LAB1

- **1A — stabilizacja**: testy baseline, usunięcie nadmiarowych logów, kontrola otwarcia/zapisu/duplikacji.
- **1B — minimum wymaganego wyświetlania**: fit/1:1/fullscreen i jednoczesne widoczne obrazy. Jeśli bieżące MDI umożliwia to poprawnie, **nie blokować LAB1** pełną migracją do osobnych systemowych okien. Docelowa architektura jest zaakceptowana, ale jeszcze nie działa.
- **1C — histogram (P0)**: algorytm counts, statystyki, QPainter, tabela z edycją i przewijaniem.
- **1D — operacje**: OperationService, worker, rozciąganie, equalizacja, negacja, kwantyzacja i 2 progi związane z histogramem.
- **1E — domknięcie**: obrazy z 3 klas, testy, GUI smoke, opis prezentacji, tag `v0.1.0`.
- **1F — docelowa migracja GUI, nie blokuje obowiązków PDF**: `GUI-000` niezmienność „O programie”; `GUI-001` WindowManager; `GUI-002` launcher; `GUI-003` systemowe okna obrazów; `GUI-004` niemodalne narzędzia; `UX-001` układanie i synchronizacja okien. Dodatkowo L1-026 (mapa LUT), ewentualny light mode. Wdrożenia w osobnych ticketach; jeśli konieczne, realizować po LAB2 gate zamiast łamać regułę sekwencji laboratoriów.

Warto utrzymywać działające inkrementy przez małe PR/commity, ale **nie nazywać podetapu wydaniem LAB1, dopóki nie spełnia wszystkiego**.

## Decyzja o terminie migracji UI

- **MUST wg PDF:** jednoczesne obrazy, zapis/duplikacja, 3 wymagane tryby skalowania. Obecne MDI może spełnić ten warunek po domknięciu testów.
- **TARGET UX-02:** osobne okna systemowe są zaakceptowaną wizją produktu, nie ukrytym dodatkowym warunkiem LAB1.
- Migrować po stabilizacji minimalnego wydania (preferowane po `v0.2.0`, jeżeli deadline LAB1/2 wymaga skupienia się na funkcjach). Wydanie z nowym GUI tylko po testach Windows i testach `ABOUT-01`.
- Nie deklarować statusu `IMPLEMENTED` dla `GUI-001..004`, jeśli mamy tylko dokumenty.

## Workflow gałęzi

```
main                 → stabilne zaakceptowane wydanie
feature/L1-011-histogram-plot
feature/L2-011-kirsch
fix/L3-006-graphcut-boundary
release/v0.1.0       → krótkie przygotowanie wersji
```

Dla pracy solo prostsze `main` + krótkotrwałe feature branches też działa. PR / zmiana musi zawierać test, wymaganie i screen, gdy dotyczy GUI. Każdy release otrzymuje tag, `docs/releases/CHANGELOG.md` i checklistę.

## Kryterium wejścia do ticketu

1. PDF i numer zadania wskazany; masz wyniki przykładowe / macierz testową.
2. Algorytm opisany krokami, wiadomo, których bibliotek nie wolno wywołać.
3. Znamy wejścia, wyjścia, zakresy parametrów, politykę brzegów i błędy.
4. Ticket nie ma nierozwiązanej zależności `DEC-xx`.

## Kryterium zakończenia ticketu

Kod, testy, czytelne UI, obsługa błędów, dokumentacja, demo. Końcowy status `ACCEPTED` dopiero po code review i uruchomionym smoke.

## Projektowana kolejność (critical path)

`L1-001→L1-002→L1-009→L1-011→L1-014→L1-016..021→L1-025 → L2-001→L2-002..013→L2-015 → L3-005..007→L3-013 → L4-001..009→L5-006→L6-006` (równolegle do LAB1 obowiązkowe I/O i fit/fullscreen/1:1).

To **zależności**, nie deklaracja liczby tygodni. Zgłoszony deadline LAB1 oraz LAB2: **2026-11-20 23:00 Europe/Warsaw**. Nie jest to obietnica ukończenia ani powód do oznaczania częściowych funkcji jako `ACCEPTED`.
