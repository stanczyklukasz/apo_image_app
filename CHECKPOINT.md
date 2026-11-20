# CHECKPOINT — APO Studio / 2026-11-20

**Status:** decyzje projektowe utrwalone; **nie oznacza to implementacji ani zaliczenia LAB**. Ten plik jest główną kartą przekazania pracy między ChatGPT, Codex CLI i kolejnymi sesjami.

## Szybki start

1. Przeczytaj `AGENTS.md` (w repo), ten checkpoint oraz `docs/requirements/sources-and-conflicts.md`.
2. Otwórz **oryginalny PDF laboratorium**: `docs/LAB1_APOZ2026_2027.pdf` (kolejne: `LAB2_...`, `Lab3_...`, itd.). PDF ma pierwszeństwo przed naszym Markdown.
3. Przeczytaj `docs/decisions/decision-log.md` i `docs/engineering/algorithm-policy-strict.md`.
4. Otwórz `backlog/backlog.csv`, wybierz ticket według `docs/releases/release-plan.md` i sprawdź zależności.
5. **Aktualny etap: LAB 1.** Nie wdrażaj algorytmów LAB 2 przed zatwierdzeniem `v0.1.0` (wyjątek tylko jeśli użytkownik jawnie zmieni tę regułę).
6. Zacznij od `L1-001` (baseline), następnie `L1-002`; szczegółowy prompt: `docs/engineering/codex-handoff.md`.

## Potwierdzone ustalenia

- **Baza:** `feat_apo1`, Python + `uv`, PySide6, NumPy, Windows 11 x64; nie przepisywać projektu od zera.
- **Kolejność:** LAB 1 → release `v0.1.0` → LAB 2 → `v0.2.0` → LAB 3 → `v0.3.0` → LAB 4 → `v0.4.0` → LAB 5/6. Nie deklarować wydania bez testów i odbioru.
- **Wymóg LAB 1:** histogram zliczany ręcznie i słupki rysowane pojedynczo (`QPainter` + własna normalizacja); zakaz `plt.bar`, `cv2.calcHist`, `np.histogram` i analogicznych skrótów.
- **LUT:** obowiązkowa, edytowalna robocza **kopia liczników histogramu**, przewijanie i kroki 1/10/50 wg W1, natychmiastowe odróżnienie od liczników źródłowych; edycja nie zmienia oryginalnego obrazu. Dodatkowo **drugi widok LUT mapowania jasności** `p→q` i zastosowanie do nowego dokumentu (feature EXTRA, nie ukryty wymóg PDF).
- **Progowanie odwrotne zachowujące szarości:** decyzja użytkownika: `p <= t -> p`, `p > t -> 0`, próg w kontekście widocznego histogramu. To **nasza przyjęta definicja**, nie dosłowny wzór z PDF.
- **OpenCV:** I/O dozwolone; LAB 1 algorytmy manualne, LAB 2 zad. 1 BEZ OpenCV, LAB 2 zad. 2–5 GOTOWE FUNKCJE OpenCV DOZWOLONE zgodnie z instrukcją po zad. 1. LAB 3–4 brak blankietowego zezwolenia — przed użyciem gotowej procedury sprawdzić PDF i decyzję.
- **UX:** dark domyślnie; zoom `+/-` (przyciski i skróty), 100%, Fit, pełny ekran, pole procentowe (np. 73%), `Ctrl` + kółko do powiększania, samo kółko do przewijania. `Ctrl` oznacza standardowy modyfikator Qt (oba fizyczne klawisze Ctrl); wymaganie tylko lewego Ctrl nie zostało technicznie zatwierdzone. Równoczesne obrazy obligatoryjne (L1-007); docelowe single/compare/grid i opcjonalna synchronizacja zoom/pan w EXTRA UX-001 (bez blokowania wydania). Light mode — opcjonalnie później.
- **Termin przekazany przez użytkownika:** LAB 1 i LAB 2 — 2026-11-20 23:00 czasu lokalnego Europe/Warsaw. Jest to deadline, **nie dowód osiągalności**. Najpierw wymagania, minimalne sprawne GUI; dodatkowy polish bez blokowania algorytmów.
- **16-bit:** nie planujemy bez wyraźnego wymagania.
- **GraphCut LAB 3:** wariant nierozstrzygnięty; LAB 4: Hough/inpainting nadal do wyboru. Nie wpisywać przypuszczeń jako decyzji.

## Priorytety krótkoterminowe

1. **L1-001, L1-002:** baseline, testy, drobne naprawy.
2. **Obowiązkowe funkcje LAB 1:** tryby wyświetlania, równoczesne obrazy, tablica LUT, ręczny wykres i statystyki, operacje histogramowe/punktowe, testowe obrazy.
3. **Gate LAB 1:** testy, GUI smoke na Windows 11 x64, dowody, tag `v0.1.0`. Nie nazywaj częściowego wyniku pełnym wydaniem.
4. **LAB 2:** zgodnie z PDF, po gate; testy regresji LAB 1.
5. **Extra UX-001 oraz LUT mapowania L1-026:** w wolnych slotach, bez opóźniania krytycznych elementów PDF.

## Stan faktyczny

- Paczka zawiera przede wszystkim **aktualizację dokumentacji i backlogu**, a nie nowe działające funkcje.
- Bazowy kod aplikacji `.py` nie został zmieniony w tym checkpoincie.
- Poprzednio odnotowano `19 passed` dla testów histogramu w środowisku inspekcji (nie jest to nowa weryfikacja GUI).
- Użytkownik powinien zweryfikować uruchomienie PySide6 na Windows 11 x64; brak lokalnego smoke nie może zostać przedstawiony jako PASS.

## Pliki kanoniczne

- `docs/decisions/decision-log.md` — przyjęte decyzje i otwarte zależności;
- `docs/requirements/traceability.md` — co wymaga PDF, obecne statusy i dowody;
- `docs/requirements/lab-01.md`, `lab-02.md` — zakres zadań;
- `docs/engineering/algorithm-policy-strict.md` — polityka OpenCV;
- `docs/design/ux-ui-spec.md` — szczegóły GUI;
- `backlog/backlog.csv` — ticket do wykonania;
- `docs/releases/release-plan.md` — etapowanie;
- `docs/engineering/codex-handoff.md` — gotowy prompt startowy i zasady handoff.

**Checkpoint nie zastępuje oryginalnych PDF-ów.** Jeśli źródło i dokument planistyczny się różnią, zaktualizuj plan po sprawdzeniu PDF.
