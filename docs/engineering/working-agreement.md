# Kontrakt pracy: ChatGPT / Codex CLI / Git

Ten plik uzupełnia, ale nie zastępuje istniejącego `AGENTS.md` w repo.

## Pierwsze 60 sekund każdego zadania

1. Otwórz `AGENTS.md`, właściwy `docs/requirements/lab-NN.md`, `docs/requirements/traceability.md`, `docs/engineering/algorithm-policy-strict.md` oraz powiązany PDF.
2. Zweryfikuj, że jest to **aktywny LAB** i release poprzedniego LAB został zatwierdzony.
3. Sprawdź `backlog/backlog.csv` dla ticketu, jego zależności i kryteriów odbioru.
4. Przeczytaj `CHECKPOINT.md` oraz `docs/decisions/decision-log.md`; otwarte `DEC-xx` weryfikuj przed pracą nad zależnym ticketem.
5. Zaplanuj zmiany małymi krokami, zachowaj warstwy.

## Zatwierdzona wizja GUI (UX-02) i zabezpieczenie „O programie”

- Zamiast jednego dużego okna docelowo: `LauncherWindow` + niezależne top-level `ImageWindow` + niemodalne `ToolWindow`, `WindowManager`. Nie implementować QSplitter/dock/grid jako finalnego workspace.
- Obecne `QMdiArea` dopuszczalne **przejściowo**, bez obniżania wymagań PDF.
- W oknach używaj `document_id`, a nie globalnego „last loaded” do operacji.
- NIGDY nie modyfikować `O programie`; weryfikacja `ABOUT-01` przed i po migracji (`docs/engineering/about-dialog-immutable.md`).
- Nie robić dużego refaktoru GUI wraz z implementacją nowych algorytmów; pracować `GUI-000..004`, `UX-001` po stabilizacji podstaw.

## Format zadania do Codex

```
Zrealizuj ticket L1-011 z backlog/backlog.csv.
Źródło normatywne: docs/LAB1_APOZ2026_2027.pdf, zadanie 3.
Przed kodowaniem przeczytaj: AGENTS.md,
  docs/requirements/lab-01.md,
  docs/engineering/algorithm-policy-strict.md,
  docs/engineering/algorithm-design-notes.md,
  docs/architecture/target-architecture.md.
Zakaz: automatyczne generowanie histogramu i słupków (np. plt.bar,
  QBarSeries, cv2.calcHist, np.histogram, np.bincount).
Implementacja: użyj counts z manualnego algorytmu, policz max i
  wysokości słupków w pętli, rysuj QPainter.
Tests: ręczna skala + zero max + resize + RGB.
Dokończenie: testy, ruff/pyright, screenshot (jeśli dostępny), dokumentacja,
  update traceability i ticket status. Nie ruszaj LAB2.
```

## Szablon PR/patch

```
# Ticket / PDF
- L1-011, LAB1 zad.3, strona 1
# Co zmieniono
- ...
# Dowód manualnego algorytmu
- Pętle, wzory, brak wywołań zabronionych: ...
# Testy
- pytest: PASS/FAIL/NOT_RUN
- ruff: PASS/FAIL/NOT_RUN
- pyright: PASS/FAIL/NOT_RUN
- GUI smoke: PASS/FAIL/NOT_RUN
# Dowody wizualne
- screenshot, dane wejściowe, wynik
# Ryzyka / ograniczenia
- ...
# Status macierzy wymagań
- IMPLEMENTED / TESTED / ACCEPTED
```

## Reguły przed mergem

- Jeden ticket/PR, chyba że małe powiązane zmiany; bez LAB2 w gałęzi LAB1.
- Testy tiny arrays muszą być widoczne przed implementacją UI.
- Nie dopisywać rzekomo „zrobione” w README bez testu.
- W `algorithms/` obowiązuje rozdzielenie obliczeń od Qt, plików i UI.
  OpenCV jest dopuszczone od LAB2 zad. 2, w tym w LAB3 i LAB4.
  LAB1 i LAB2 zad. 1 zachowują ręczne algorytmy. [DEC-10](../decisions/decision-log.md)
- Kiedy nowy kod ma więcej niż dwie interpretacje parametru, zaktualizować `docs/decisions/open-questions.md` lub ADR.
- Nie kopiować kodu referencyjnych projektów w miejsce własnego algorytmu.
- Po releasie LAB przyjmujemy tylko bugfixy do poprzednich LAB; nowy zakres przechodzi do kolejnego LAB.

## Reguła aktualizowania dokumentacji

- `docs/requirements/lab-NN.md`: co jest wymagane.
- `docs/requirements/traceability.md`: status wymogu i dowód.
- `backlog/backlog.csv`: ticket i status.
- `docs/architecture/target-architecture.md`: gdy zmienia się kontrakt/warstwy.
- `docs/engineering/algorithm-design-notes.md`: gdy wybierasz wariant funkcji/maski.
- `docs/releases/CHANGELOG.md`: po wydaniu.
- `docs/decisions/open-questions.md`: pytania i rozstrzygnięcia.

## Weryfikacja ręczna zakazanych skrótów

Szukaj w katalogu `app/src/apo/algorithms` m.in.: `cv2.` (sprawdź **gdzie** zostało użyte, nie traktuj automatycznie jako błędu LAB2 zad.2–5), `np.histogram`, `np.bincount`, `np.median`, `np.where`, `np.convolve`, `scipy.ndimage`, `ImageOps.equalize`, `plt.bar`. Automatyczne skanowanie nie zastępuje review, bo aliasy i zewnętrzne funkcje mogą ukrywać to samo.

## Repo skills

Przy pracach nad kodem korzystać z istniejących repo-scoped skills `$implement-course-feature`, `$implement-manual-algorithm`, `$build-ui-feature`, `$review-course-compliance`, bez modyfikowania ich przed rozpoczęciem LAB1.
