# CHECKPOINT — APO Studio / 2026-11-20

**Status: LAB1 I NATYWNE GUI ZAIMPLEMENTOWANE W KODZIE, ALE JESZCZE NIEZWERYFIKOWANE NA WINDOWS. LAB1 v0.1.0 NIEZATWIERDZONE.** Ten plik jest główną kartą przekazania pracy między ChatGPT, Codex CLI i kolejnymi sesjami.

## Aktualizacja UX-03 — ostatnie uzgodnienia i stan kodu

- **Launcher:** jedynie `Otwórz obrazy…`, lista z aktywacją dwuklikiem, menu `Plik/Okna/O programie`. Brak tekstu wprowadzającego oraz przycisków duplikowania, zapisu, zamykania, histogramu, LUT, przekształceń. Synchronizacja zoom/pan jest w menu `Okna`.
- **Okna obrazów:** nazwy menu są funkcjonalne: `Analiza`, `Przekształcenia` (Negacja, Redukcja poziomów szarości, Rozciąganie histogramu, Wyrównywanie histogramu), `Progowanie` dla szarości. Wywołania kierują do istniejącego narzędzia z wybraną opcją.
- **Histogramy:** szarości = istniejące okno **z progowaniem, bez zmian**. RGB = 3 niezależne okna histogramu R/G/B; RGBA = 4 R/G/B/A. Każde liczy ręcznie i rysuje przez QPainter, z własnymi statystykami. Nowe okna mają dokument ID i są zamykane razem ze źródłem; ponowne wywołanie aktywuje już otwarte.
- **LUT:** bez zmian, także dla RGBA ma nadal kolumny R/G/B; tylko dodatkowe okno histogramu wykazuje kanał A.
- **Regresje:** poprawiono odczyt przezroczystego PNG RGBA o równych składowych RGB — nie gubi A; tytuł i tekst „O programie” nadal nienaruszalne.
- **Testy tej wersji:** 47 nie-GUI PASS, syntax compile PASS. GUI/PySide6 na Windows nadal NOT_RUN; v0.1.0 NIEZATWIERDZONE. Historia 44 PASS poniżej dotyczy poprzedniego stanu.

## Szybki start

1. Przeczytaj `AGENTS.md` (w repo), ten checkpoint oraz `docs/requirements/sources-and-conflicts.md`.
2. Otwórz **oryginalny PDF laboratorium**: `docs/LAB1_APOZ2026_2027.pdf` (kolejne: `LAB2_...`, `Lab3_...`, itd.). PDF ma pierwszeństwo przed naszym Markdown.
3. Przeczytaj `docs/decisions/decision-log.md` i `docs/engineering/algorithm-policy-strict.md`.
4. Otwórz `backlog/backlog.csv`, wybierz ticket według `docs/releases/release-plan.md` i sprawdź zależności.
5. **Aktualny etap: LAB 1.** Nie wdrażaj algorytmów LAB 2 przed zatwierdzeniem `v0.1.0` (wyjątek tylko jeśli użytkownik jawnie zmieni tę regułę).
6. Zacznij od `IMPLEMENTATION_CHECKPOINT_LAB1_NATIVE.md`, testów GUI na Windows i korekt integracji; nie powtarzaj od zera L1-001. Gate: `L1-025`.

## Potwierdzone ustalenia

- **Baza:** `feat_apo1`, Python + `uv`, PySide6, NumPy, Windows 11 x64; nie przepisywać projektu od zera.
- **Kolejność:** LAB 1 → release `v0.1.0` → LAB 2 → `v0.2.0` → LAB 3 → `v0.3.0` → LAB 4 → `v0.4.0` → LAB 5/6. Nie deklarować wydania bez testów i odbioru.
- **Wymóg LAB 1:** histogram zliczany ręcznie i słupki rysowane pojedynczo (`QPainter` + własna normalizacja); zakaz `plt.bar`, `cv2.calcHist`, `np.histogram` i analogicznych skrótów.
- **LUT:** obowiązkowa, edytowalna robocza **kopia liczników histogramu**, przewijanie i kroki 1/10/50 wg W1, natychmiastowe odróżnienie od liczników źródłowych; edycja nie zmienia oryginalnego obrazu. Dodatkowo **drugi widok LUT mapowania jasności** `p→q` i zastosowanie do nowego dokumentu (feature EXTRA, nie ukryty wymóg PDF).
- **Progowanie odwrotne zachowujące szarości:** decyzja użytkownika: `p <= t -> p`, `p > t -> 0`, próg w kontekście widocznego histogramu. To **nasza przyjęta definicja**, nie dosłowny wzór z PDF.
- **OpenCV:** I/O dozwolone; LAB 1 algorytmy manualne, LAB 2 zad. 1 BEZ OpenCV, LAB 2 zad. 2–5 GOTOWE FUNKCJE OpenCV DOZWOLONE zgodnie z instrukcją po zad. 1. LAB 3–4 brak blankietowego zezwolenia — przed użyciem gotowej procedury sprawdzić PDF i decyzję.
- **UX / zaakceptowane UX-02:** mały **LauncherWindow** + niezależne top-level **ImageWindow** dla każdego obrazu + niemodalne **ToolWindow** (histogram, LUT, operacje), nadzorowane przez `WindowManager`. Docelowo NIE budować jednego dużego okna z `QSplitter`/dokami/zakładkami; porównanie przez układanie systemowych okien. Pełna migracja jest dodatkiem ponad minimalne wymagania PDF i nie blokuje v0.1.0, jeżeli obecne MDI spełnia LAB1. `docs/design/ux-ui-spec.md` i ADR-0005.
- **Zoom i styl:** ciemny motyw domyślny, Fit, 100%, fullscreen, +/- i skróty, dowolna skala %, `Ctrl` + kółko do zoomu, samo kółko do przewijania; `Ctrl` to standardowy `Qt.ControlModifier` (oba klawisze). Opcjonalna synchronizacja zoom/pan dla wskazanych okien w `UX-001`, light mode extra.
- **Termin przekazany przez użytkownika:** LAB 1 i LAB 2 — 2026-11-20 23:00 czasu lokalnego Europe/Warsaw. Jest to deadline, **nie dowód osiągalności**. Najpierw wymagania, minimalne sprawne GUI; dodatkowy polish bez blokowania algorytmów.
- **NIE ZMIENIAĆ „O programie”:** tytuł i treść dialogu są nienaruszalne (także po przeniesieniu akcji do launchera). Wzorzec i SHA-256: `docs/engineering/about-dialog-immutable.md`; bilet `GUI-000` dodaje test regresji.
- **16-bit:** nie planujemy bez wyraźnego wymagania.
- **GraphCut LAB 3:** wariant nierozstrzygnięty; LAB 4: Hough/inpainting nadal do wyboru. Nie wpisywać przypuszczeń jako decyzji.

## Priorytety krótkoterminowe

1. **L1-001, L1-002:** baseline, testy, drobne naprawy.
2. **Obowiązkowe funkcje LAB 1:** tryby wyświetlania, równoczesne obrazy, tablica LUT, ręczny wykres i statystyki, operacje histogramowe/punktowe, testowe obrazy.
3. **Gate LAB 1:** testy, GUI smoke na Windows 11 x64, dowody, tag `v0.1.0`. Nie nazywaj częściowego wyniku pełnym wydaniem.
4. **LAB 2:** zgodnie z PDF, po gate; testy regresji LAB 1.
5. **GUI-000..004 oraz UX-001 mają implementację w źródłach**; Windows GUI smoke pozostaje do wykonania. Nie reimplementować MDI w miejsce zaakceptowanego GUI.
6. **Extra LUT mapowania L1-026:** w wolnych slotach, bez opóźniania krytycznych elementów PDF.

## Stan faktyczny

- Kod zawiera własne algorytmy LAB1, ręczny wykres, LUT, dark mode, launcher oraz niezależne systemowe okna obrazów i narzędzi; `QMdiArea` usunięto ze ścieżki uruchamiania.
- **44 testy niezależne od Qt: PASS; `compileall`: PASS.** Pełny `pytest`: NIE MOŻNA URUCHOMIĆ lokalnie, ponieważ PySide6 nie jest dostępne. GUI Windows, `ruff`, `pyright`: NOT_RUN.
- Szczegółowa macierz funkcji, testów i blokad: `IMPLEMENTATION_CHECKPOINT_LAB1_NATIVE.md`.
- Odbiór LAB1 i tag `v0.1.0` czekają na smoke Windows 11 x64 i decyzję użytkownika. LAB2 nie został rozpoczęty.

## Pliki kanoniczne

- `docs/decisions/decision-log.md` — przyjęte decyzje i otwarte zależności;
- `docs/requirements/traceability.md` — co wymaga PDF, obecne statusy i dowody;
- `docs/requirements/lab-01.md`, `lab-02.md` — zakres zadań;
- `docs/engineering/algorithm-policy-strict.md` — polityka OpenCV;
- `docs/design/ux-ui-spec.md` — szczegóły GUI;
- `backlog/backlog.csv` — ticket do wykonania;
- `docs/releases/release-plan.md` — etapowanie;
- `docs/engineering/codex-handoff.md` — gotowy prompt startowy i zasady handoff;
- `docs/architecture/adr/0005-launcher-native-windows.md` — nowy model GUI;
- `docs/engineering/about-dialog-immutable.md` — niezmienialny tekst „O programie”.

**Checkpoint nie zastępuje oryginalnych PDF-ów.** Jeśli źródło i dokument planistyczny się różnią, zaktualizuj plan po sprawdzeniu PDF.
