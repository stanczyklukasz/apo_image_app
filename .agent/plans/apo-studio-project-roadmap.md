# ExecPlan — APO Studio, całościowy cykl prac

Status: CHECKPOINT 2026-11-20 — zakres i polityka OpenCV uzgodnione dla LAB1/2; implementacja NIE rozpoczęta w tym kroku. Nie realizować całego planu jednym PR.

## Cel

Ewolucja `feat_apo1` do programu zgodnego z PDF LAB1–6, z manualnymi algorytmami, testami i release per LAB.

## Jak uruchomić zadania

1. `backlog/backlog.csv` jest kanoniczną listą ticketów (liczba w aktualnym CSV; aktualnie 81).
2. Wybieraj pierwszy `NOT_STARTED`, którego zależności są zakończone.
3. Przed rozpoczęciem przeczytaj `docs/requirements/lab-NN.md` i właściwy PDF.
4. Dla ticketu wielomodułowego zakładaj krótkotrwały szczegółowy ExecPlan w `.agent/plans/L1-xxx.md` z niezbędnymi testami.
5. Po akceptacji wpisz status `ACCEPTED` i dołącz dowód; nie zaczynaj LAB2, dopóki LAB1 release `v0.1.0` nie jest zaakceptowany.

## Pierwsza seria ticketów

- L1-001 — baseline test/GUI na Windows i lista ryzyk.
- L1-002 — usuń krytyczny `print(pixels)` i popraw dokumentację UI.
- L1-003/004/005 — minimum dark shell, fit/100%, +/- i Ctrl+wheel. Nie opóźniać histogramu pełną przebudową workspace.
- L1-006/007/008 — fullscreen, równoczesne obrazy, regresja I/O; docelowe compare/grid+sync jest ticketem EXTRA UX-001, nie blokuje gate.
- L1-009/010/011/012 — histogram + statystyki + manualny wykres + powiązane okno narzędzia (tymczasowo może być legacy dialog).
- L1-013/014/015 — QAbstractTableModel + **edytowalna robocza kopia liczników** LUT + przewijanie 1/10/50; L1-026 drugi widok mapowania jako EXTRA.
- L1-016..021 — operacje LAB1; L1-022 — dane własne.
- L1-023/024 — wspólny OperationService/worker w miarę integracji.
- L1-025 — oficjalny release LAB1, tylko po dowodach; następnie LAB2 (zad.1 manualne, zad.2–5 dopuszczone OpenCV).
- Target UX-02: osobne systemowe okna `GUI-000..004` i synchronizacja/arrange `UX-001` jako migracja po stabilnym baseline; nie `QSplitter`/dock/grid w jednym oknie. Tekst „O programie” jest IMMUTABLE (`ABOUT-01`).

## Decyzje wymagające potwierdzenia

`DEC-01` oraz `DEC-02` **zamknięte**: dwa modele LUT (mapa jasności jako EXTRA), próg odwrotny `p<=t → p`, `p>t → 0`. Zob. `docs/decisions/decision-log.md`. Otwarte: DEC-03..08 z wyjątkiem DEC-09/10/11.

## Rejestr dowodów

- Plik źródłowy/commit
- Test i wynik (pytest)
- Screenshot demonstracyjny
- Fragment PDF zadania
- Data i osoba akceptująca
