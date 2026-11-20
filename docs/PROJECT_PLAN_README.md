> **Checkpoint UX-02:** najpierw [CHECKPOINT.md](../CHECKPOINT.md), [Codex handoff](engineering/codex-handoff.md), [ADR-0005](architecture/adr/0005-launcher-native-windows.md) i [kontrakt „O programie”](engineering/about-dialog-immutable.md). Docelowo launcher + niezależne systemowe okna; obecny kod nadal MDI.

# APO Studio — pakiet dokumentacji i planu wdrożenia

Wersja planu: 2026-11-20, **decyzje UX-02/ABOUT-01 zaakceptowane; implementacja GUI jeszcze nie**. To dokumentacja i backlog, **nie nowa implementacja**.

## Jak wdrożyć do repozytorium `feat_apo1`

1. Zrób commit albo gałąź `planning/apo-studio-roadmap` na obecnej bazie.
2. Skopiuj `docs/`, `backlog/` i `.agent/plans/` z tego pakietu do głównego katalogu repozytorium.
3. Nie nadpisuj istniejącego `AGENTS.md`; z niego korzystaj równolegle z `docs/engineering/working-agreement.md`. Można później dopisać krótkie odniesienie do dokumentów w `AGENTS.md`.
4. Zastąp stare szkicowe `docs/requirements/lab-02.md` ... `lab-06.md` nowymi wersjami z tego pakietu. Warto zachować oryginały w Git, nie kasować historii.
5. Uzupełnij odpowiedzi na pytania z `docs/decisions/open-questions.md`, zanim zostaną zaimplementowane zależne od nich operacje.
6. Realizuj `backlog/backlog.csv` według `release`, `dependency` i `priority`, nie wykonuj zakresu LAB N+1 przed zamknięciem LAB N.
7. Po każdej zmianie aktualizuj `docs/requirements/traceability.md`, changelog i checklistę wydania.

## Kolejność lektury

1. [Karta projektu i reguły](docs/project-charter.md)
2. [Źródła, hierarchia, niejednoznaczności](docs/requirements/sources-and-conflicts.md)
3. [Macierz śledzenia wymagań](docs/requirements/traceability.md)
4. [Architektura](docs/architecture/target-architecture.md)
5. [UX/UI](docs/design/ux-ui-spec.md)
6. [Polityka implementacji algorytmów](docs/engineering/algorithm-policy-strict.md)
7. [Specyfikacja algorytmiczna](docs/engineering/algorithm-design-notes.md)
8. [Testowanie](docs/engineering/test-plan.md)
9. [Backlog CSV](backlog/backlog.csv) i [epiki / kamienie milowe](backlog/epics.md)
10. [Plan wydań](docs/releases/release-plan.md) i [Definition of Done](docs/releases/definition-of-done.md)
11. [Pytania decyzyjne](docs/decisions/open-questions.md)
12. [Praca z Codex/ChatGPT](docs/engineering/working-agreement.md)

## Kluczowe zasady

- Obowiązuje PDF z LAB 1–6, nie tytuł sekcji wykładu ani wzorzec studencki.
- Wyjątek biblioteczny tylko **jawny** i opisany; dydaktyczne algorytmy piszemy ręcznie.
- Histogram: ręczne liczniki, ręczne skalowanie wysokości, rysowanie w `QPainter`, żadnych generatorów wykresu słupkowego.
- `feat_apo1` pozostaje bazą; przenosimy tylko wybrane rozwiązania POC.
- Każdy LAB zamykamy działającym wydaniem i dowodami zgodności przed następnym LAB.
- W raporcie zawsze rozróżniamy `NOT_STARTED`, `PARTIAL`, `IMPLEMENTED`, `TESTED`, `ACCEPTED`.

## Materiały wejściowe

- `apo_image_app__feat_apo1.zip` — baza projektu
- `apo_image_app__poc_v1.zip` — poprzedni prototyp
- `StudentProject.py` i `apo_od_dd.zip` — dwa referencyjne projekty studenckie
- `docs/LAB1_APOZ2026_2027.pdf`, `LAB2_APOZ2026_2027.pdf`, `Lab3_APOZ2026_2027.pdf`, `Lab4_APOZ2026_2027.pdf`, `LAB5_APOZ2026_2027.pdf`, `LAB6_APOZ2026_2027.pdf` z bazy projektu
- Wykłady W1 w bazie, W2 i W3 przesłane oddzielnie (dołączyć do `docs/references/` w repo, z szacunkiem dla praw autorskich i zasad uczelni)

Dokumenty niniejsze opisują wymogi, decyzje techniczne, ryzyka i plan. Wartości domyślne nie są przypisywane prowadzącej, o ile nie występują w PDF.
