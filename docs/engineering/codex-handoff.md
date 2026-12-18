# Handoff - LAB4

Użytkownik zamknął odbiór LAB3, w tym Otsu. Materiały demonstracyjne
LAB3 dostarczy prowadząca. Aktywny zakres to [LAB4](../../backlog/lab-04.md).
Użytkownik zamknął zadanie 1. Dla zadania 2 porównujemy detekcję
prostych Hougha i inpainting. Wybór metody zapisujemy w `DEC-08`
po decyzji użytkownika. [Checkpoint](../../CHECKPOINT.md)

## Kontekst odbioru LAB2 i morfologii LAB3

Użytkownik potwierdził akceptację prowadzącej dla zadania 3 LAB3.
Tickety `L3-008`–`L3-010` są zamknięte. Zaakceptowana funkcjonalność
obejmuje menu `Lab 3`, modalny dialog morfologii i implementację OpenCV.
Przeczytaj `docs/LAB3_MORFOLOGIA.md` oraz `backlog/lab-03.md`.
OpenCV jest dopuszczone od LAB2 zad. 2, w tym w LAB3 i LAB4.
[DEC-10](../decisions/decision-log.md) · [Plan refaktoryzacji](../../backlog/opencv-refactor.md)
Poniższa checklista LAB2 pozostaje aktualna dla zaległej weryfikacji tego etapu.

```text
Pracujemy nad APO Studio, LAB2 (kod zaimplementowany, GUI Windows jeszcze NIEZWERYFIKOWANE).
Przeczytaj: AGENTS.md, CHECKPOINT.md, docs/LAB2_IMPLEMENTATION_STATUS.md,
docs/LAB2_APOZ2026_2027.pdf, docs/engineering/lab2-gui-smoke.md,
docs/requirements/algorithm-policy.md, docs/engineering/about-dialog-immutable.md.
Nie zaczynaj LAB2 od nowa: arithmetic.py, logic.py, filters.py i ui/lab2_window.py już są.
Na Windows 11 uruchom uv sync --group dev, uv run pytest -ra,
uv run ruff check ., uv run ruff format --check ., uv run pyright, uv run apo.
Zrealizuj pełny smoke LAB2 z 2–5 operandami, RGB/rozmiar mismatch,
16 maskami filtracji, 3 rodzajami brzegów, medianą 3/5/7/9, Canny.
Sprawdź również regresję LAB1, separację RGB/RGBA histogramów,
LUT, progowanie i tekst "O programie" (bez zmiany jednego znaku).
Wykonaj poprawki tylko na podstawie wykrytych błędów i testów.
Zgłoś PASS/FAIL/NOT_RUN i dowody; nie ogłaszaj v0.2.0 bez Windows QA.
```

---

## Poprzedni handoff LAB1 — historyczny, nie jest już aktywnym poleceniem

# Aktualny handoff LAB1_NATIVE — NAJPIERW QA na Windows 11 x64

Ten plik miał wcześniej prompt fazy planowania. **Nie zaczynaj od L1-001 od zera.** Kod GUI i algorytmów już istnieje. Przeczytaj `IMPLEMENTATION_CHECKPOINT_LAB1_NATIVE.md` i oryginalny PDF.

```text
W repo APO Studio wykonaj odbiór techniczny LAB1_NATIVE na Windows 11 x64.
Otwórz AGENTS.md, CHECKPOINT.md, IMPLEMENTATION_CHECKPOINT_LAB1_NATIVE.md,
docs/LAB1_APOZ2026_2027.pdf, docs/engineering/gui-migration-checklist.md,
docs/engineering/about-dialog-immutable.md.
Uruchom uv sync --group dev, uv run pytest -ra, uv run ruff check .,
uv run ruff format --check ., uv run pyright oraz uv run apo.
Zrób smoke: minimalistyczny launcher, osobne okna, zoom, LUT, ręczne histogramy
RGB w 3 i RGBA w 4 niezależnych oknach, niezmienione progowanie szarości, operacje LAB1,
zapis/duplikację, worker i zamykanie. Napraw tylko wykryte błędy, dodaj testy.
O programie — bez zmian nawet jednego znaku, sprawdzaj SHA256.
Nie używaj OpenCV do algorytmów LAB1. Nie zaczynaj LAB2.
Każdy test raportuj PASS/FAIL/NOT_RUN; nie twórz tagu v0.1.0 bez odbioru.
```

---

## Handoff archiwalny z fazy planowania (nie uruchamiać ponownie L1-001)

# Handoff — ChatGPT ↔ Codex CLI (checkpoint 2026-11-20)

## Użycie

W repo zawierającym `AGENTS.md` można wkleić poniższy prompt do Codex CLI. Najpierw **jedno zadanie**, nie cały LAB naraz. Dla kolejnych zadań zmieniaj ID, a przy przejściu między laboratoriami wymagaj release gate.

```text
Pracujemy nad APO Studio na bazie istniejącego feat_apo1.
Przed jakąkolwiek edycją PRZECZYTAJ: AGENTS.md, CHECKPOINT.md,
docs/decisions/decision-log.md, docs/requirements/sources-and-conflicts.md,
docs/engineering/algorithm-policy-strict.md,
docs/architecture/adr/0005-launcher-native-windows.md,
docs/engineering/about-dialog-immutable.md,
docs/releases/release-plan.md, backlog/backlog.csv.
Potwierdź aktywny LAB (aktualnie LAB1), stan zależności i otwarte DEC-xx.
Następnie wykonaj WYŁĄCZNIE ticket L1-001 z backlog/backlog.csv.
Normatywne źródło dla LAB1: docs/LAB1_APOZ2026_2027.pdf.
Nie zmieniaj algorytmów innych LAB ani nie wykonuj pełnej przebudowy UI.
TARGET GUI UX-02: launcher + top-level image windows + modeless tools,
WindowManager. Obecny QMdiArea jest przejściowy; nie buduj QSplitter/centralnej
siatki jako docelowego GUI. "O programie" — NIE ZMIENIAJ ANI ZNAKU TEKSTU/TYTUŁU.
Zachowaj architekturę i uruchom możliwe testy/lint/pyright.
W raporcie wypisz: zmienione pliki, spełnione kryteria, PASS/FAIL/NOT_RUN,
ryzyka, i następny ticket. Zaktualizuj status w backlogu i traceability
TYLKO zgodnie z rzeczywistymi dowodami. Nie deklaruj sukcesu GUI bez smoke na Windows.
```

## Gdy ticket dotyczy GUI

- Przeczytaj `docs/design/ux-ui-spec.md`, ADR-0005, `docs/engineering/about-dialog-immutable.md` i `AGENTS.md`.
- Najpierw `GUI-000` (test About), potem `GUI-001` (WindowManager), `GUI-002` (launcher), `GUI-003` (top-level ImageWindow), `GUI-004` (modeless ToolWindow), `UX-001` (arrange i sync).
- Przeniesienie `O programie` do innego menu **nie pozwala na zmianę ani jednego znaku** tekstu/tytułu, wliczając polskie znaki.
- Każdy ticket raportuje rzeczywisty smoke Windows lub `NOT_RUN`. Nie usuwać MDI przed pełnymi testami nowej ścieżki.

## Przy LAB1 histogramie

- Zad.2: ręczne 256 liczników (R/G/B), edytowalna **kopia robocza**, reset, przewijanie 1/10/50; mapa przekodowań jasności w ticket EXTRA L1-026, docelowe układanie/synchronizacja **osobnych okien systemowych** w EXTRA UX-001 (bez QSplitter).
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
