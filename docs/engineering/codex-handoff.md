# Handoff — ChatGPT ↔ Codex CLI (checkpoint 2026-11-20)

## Użycie

W repo zawierającym `AGENTS.md` można wkleić poniższy prompt do Codex CLI. Najpierw **jedno zadanie**, nie cały LAB naraz. Dla kolejnych zadań zmieniaj ID, a przy przejściu między laboratoriami wymagaj release gate.

```text
Pracujemy nad APO Studio na bazie istniejącego feat_apo1.
Przed jakąkolwiek edycją PRZECZYTAJ: AGENTS.md, CHECKPOINT.md,
docs/decisions/decision-log.md, docs/requirements/sources-and-conflicts.md,
docs/engineering/algorithm-policy-strict.md,
docs/releases/release-plan.md, backlog/backlog.csv.
Potwierdź aktywny LAB (aktualnie LAB1), stan zależności i otwarte DEC-xx.
Następnie wykonaj WYŁĄCZNIE ticket L1-001 z backlog/backlog.csv.
Normatywne źródło dla LAB1: docs/LAB1_APOZ2026_2027.pdf.
Nie zmieniaj algorytmów innych LAB ani nie wykonuj pełnej przebudowy UI.
Zachowaj architekturę i uruchom możliwe testy/lint/pyright.
W raporcie wypisz: zmienione pliki, spełnione kryteria, PASS/FAIL/NOT_RUN,
ryzyka, i następny ticket. Zaktualizuj status w backlogu i traceability
TYLKO zgodnie z rzeczywistymi dowodami. Nie deklaruj sukcesu GUI bez smoke na Windows.
```

## Przy LAB1 histogramie

- Zad.2: ręczne 256 liczników (R/G/B), edytowalna **kopia robocza**, reset, przewijanie 1/10/50; mapa przekodowań jasności w ticket EXTRA L1-026, docelowe compare/grid+sync w EXTRA UX-001.
- Zad.3: ręczna normalizacja `h = count / maxCount * plotHeight`, każdy słupek przez QPainter; nie korzystać z `plt.bar`, `np.histogram`, `cv2.calcHist`.
- Zad.4/5: bez OpenCV. Dla progowania odwrotnego `p<=t -> p; p>t -> 0`, granica uwzględniona.
- I/O przez OpenCV wolne; QThread responsywność, nie automatyczne przyspieszenie.

## Przy LAB2 (dopiero po v0.1.0)

- LAB2 zad.1 **bez OpenCV**.
- LAB2 zad.2–5 **OpenCV dozwolone** na podstawie instrukcji po zad.1; nie trzeba manualnie implementować Canny. Filtracja i mediana **muszą** uwzględniać wszystkie reguły brzegowe; maski z W2, Kirsch nie Prewitt.
- Zapisz API, maski i parametry w dokumentacji algorytmu oraz testach.

## Format zakończenia ticketu

```text
TICKET: L1-xxx
SOURCE: LAB1 zad. x (PDF str. y)
FILES: ...
TESTS: pytest PASS/FAIL/NOT_RUN; ruff ...; pyright ...; GUI Windows ...
ALGORITHMS: ręczne kroki / jawna zgoda na OpenCV z PDF
EVIDENCE: matrix tiny example, screenshot jeśli dostępny, output result
STATUS: NOT_STARTED/PARTIAL/IMPLEMENTED/TESTED/ACCEPTED
OPEN QUESTIONS: DEC-xx lub brak
NEXT: L1-yyy (zależność rozstrzygnięta)
```

## Dobre praktyki checkpointu

- Przed przejściem do nowej sesji uzupełnij `CHECKPOINT.md` o aktualny ticket, testy i aktywny release.
- `docs/decisions/decision-log.md` przechowuje decyzje; `open-questions.md` tylko niezamknięte wątpliwości.
- Zachowuj osobne commity na ticket; screenshot GUI/Windows uznawaj za dowód dopiero po rzeczywistym uruchomieniu.
- Do nowej rozmowy ChatGPT możesz dołączyć aktualny ZIP repo i wskazać `CHECKPOINT.md`.
