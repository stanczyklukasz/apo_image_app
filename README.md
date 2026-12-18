# APO Studio — Algorytmy Przetwarzania Obrazów

**LAB 1:** użytkownik uznał za funkcjonalnie ukończone (formalny odbiór Windows nadal otwarty). **LAB 2:** algorytmy i narzędzie GUI dodane; trwa walidacja na Windows 11 x64. Nie jest to jeszcze zatwierdzony release `v0.2.0`. Szczegóły: `docs/LAB2_IMPLEMENTATION_STATUS.md`.

## Uruchomienie na Windows 11 x64

Wymaga [uv](https://docs.astral.sh/uv/) i środowiska Python określonego w `.python-version`.

```powershell
uv sync --group dev
uv run apo
```

Alternatywnie: `uv run python -m apo`.

Aby sprawdzić projekt przed prezentacją:

```powershell
uv run pytest -ra
uv run ruff check .
uv run ruff format --check .
uv run pyright
```

## Interfejs (nowa implementacja UX-02)

- **Launcher:** wyłącznie przycisk **Otwórz obrazy**, lista obrazów i podstawowe menu `Plik / Okna / O programie`. Dwuklik na liście aktywuje okno obrazu. Operacje i zapis są dostępne bezpośrednio w oknach obrazów; synchronizacja zoom/pan jest w `Okna`. Brak opisów instruktażowych w launcherze.
- **Każdy obraz:** niezależne systemowe okno Windows, które można przenieść, zminimalizować i położyć obok innych. Menu `Plik / Obraz / Analiza / Przekształcenia / Widok`; nazwy operacji są użytkowe, np. `Negacja`, `Redukcja poziomów szarości`, `Rozciąganie histogramu`, `Wyrównywanie histogramu`.
- **Widok:** domyślnie Dopasuj do okna, oryginalny rozmiar 100%, dowolny zoom np. 73%, +/−, Ctrl+0 (Fit), Ctrl+1 (100%), Ctrl++/Ctrl+−, Ctrl+kółko (zoom), samo kółko (przewijanie), F11 (pełny ekran), Esc (powrót).
- **Okna → Obok siebie / siatka / Kaskadowo:** rozmieszcza niezależne okna; **Okna → Synchronizuj powiększenie i przesuwanie** przełącza link zoom/pan.
- **Histogram:** obrazy szare zachowują istniejący histogram **z progowaniem**. Dla RGB otwierają się 3 osobne okna histogramów (R/G/B); dla RGBA **4** (R/G/B/A), z osobnymi statystykami i ręcznymi słupkami `QPainter`. Ponowne uruchomienie aktywuje okna już otwarte. **LUT** i progowanie pozostają bez zmian. Narzędzia nie zamykają obrazu.
- **Rezultat operacji:** zawsze nowe okno obrazu, a źródło pozostaje niezmienione.

## Zakres LAB 2 (najnowsze)

Z menu okna obrazu wybierz **LAB 2 - operacje na obrazach / Arytmetyka, logika, filtry i krawędzie…**. W narzędziu wybierz funkcję, opcjonalne obrazy B–E i parametry. Każdy wynik otwiera się w nowym oknie. Instrukcja wszystkich opcji: [`docs/LAB2_JAK_KORZYSTAC.md`](docs/LAB2_JAK_KORZYSTAC.md). Implementacja, polityka OpenCV i testy: [`docs/LAB2_IMPLEMENTATION_STATUS.md`](docs/LAB2_IMPLEMENTATION_STATUS.md). Checklista: [`docs/engineering/lab2-gui-smoke.md`](docs/engineering/lab2-gui-smoke.md).

### Lab 3 - morfologia (zadanie 3)

W oknie obrazu szarego wybierz **Lab 3 / Morfologia…**. Modalny dialog pozwala
wybrać erozję, dylację, otwarcie lub zamknięcie oraz element 5x5 (krzyż/prostokąt),
z podglądem macierzy. Obliczenia używają OpenCV na polecenie użytkownika i tworzą nowy obraz. Instrukcja,
reguła brzegów i odbiór: [`docs/LAB3_MORFOLOGIA.md`](docs/LAB3_MORFOLOGIA.md).
To implementacja zadania 3, bez deklaracji ukończenia całego LAB3.

## Zakres LAB 1

| PDF | Implementacja |
|---|---|
| Z1: BMP/TIF/PNG/JPG, otwieranie/zapis/duplikacja/wiele widoków, Fit/Full screen/100% | W kodzie; Windows QA oczekuje |
| Z2: algorytm ręcznej LUT szarości/RGB, edycja, nawigacja | W kodzie: `QAbstractTableModel`, 256 wierszy, edycja kopii, reset, kroki 1/10/50 |
| Z3: ręcznie rysowany słupkowy histogram ze statystykami | W kodzie: pętle po 256 słupkach, `QPainter`, N/średnia/mediana/σ/min/max |
| Z4: rozciąganie i selektywna equalizacja **bez OpenCV** | W kodzie: ręczne mapowanie i CDF według W1 |
| Z5: negacja, kwantyzacja, progowanie binarne i odwrotne przy widocznym histogramie **bez OpenCV** | W kodzie: progowanie odwrotne `p<=t→p`, `p>t→0` |

Dodatkowo: tablica mapowania jasności `p→q`, link zoom/pan, praca algorytmów przez `QThreadPool`, czysty dark mode, generator własnych obrazów demo.

**Polityka bibliotek:** OpenCV służy wyłącznie do dekodowania plików w LAB 1, a wymagane algorytmy są własne. Rysowanie histogramu nie korzysta z `matplotlib`, `cv2.calcHist` ani innych generatorów wykresów. Użyto standardowych komponentów PySide6.

## Testy i dokumentacja dla ChatGPT / Codex CLI

- [`CHECKPOINT.md`](CHECKPOINT.md) — aktywny checkpoint, decyzje i stan projektu.
- [`IMPLEMENTATION_CHECKPOINT_LAB1_NATIVE.md`](IMPLEMENTATION_CHECKPOINT_LAB1_NATIVE.md) — wykonane funkcje, dowody testowe i niezamknięty Windows QA.
- [`AGENTS.md`](AGENTS.md) — zasady działania agentów i ochrona materiałów kursu.
- [`docs/engineering/codex-handoff.md`](docs/engineering/codex-handoff.md) — prompt do kolejnych zadań Codex.
- [`docs/engineering/gui-smoke-ux03.md`](docs/engineering/gui-smoke-ux03.md) — test ręczny osobnych histogramów RGB/RGBA, menu i launchera na Windows.
- [`docs/LAB1_APOZ2026_2027.pdf`](docs/LAB1_APOZ2026_2027.pdf) — nadrzędna instrukcja prowadzącej.
- [`docs/engineering/about-dialog-immutable.md`](docs/engineering/about-dialog-immutable.md) — dokładny, niezmienialny tekst „O programie”.
- [`backlog/backlog.csv`](backlog/backlog.csv) — statusy ticketów LAB1 i kolejnych wydań.
- [`app/tests/fixtures/images`](app/tests/fixtures/images) — własne obrazy testowe (bimodalny, zawężony zakres, pełen zakres, RGB).

**Sprawdzone w tej wersji:** 47 testów niezależnych od GUI oraz kompilacja źródeł — PASS. **Nie sprawdzono:** uruchomienie PySide6 ani GUI Windows (brak PySide6 i dostępu do indeksu paczek w środowisku). Żaden release nie jest jeszcze zatwierdzony.

## Technologia i architektura

Python 3.14.5 według repozytorium, `uv`, PySide6, NumPy, OpenCV wyłącznie I/O dla LAB1, pytest, ruff, pyright.

```text
LauncherWindow / ImageWindow / ToolWindows
                 |
           WindowManager
                 |
       WorkspaceService, OperationService
          /                    \
      Domain              Algorithms (manual)
          \
       Infrastructure (I/O)
```

**„O programie” — oryginalny tytuł i tekst zachowane znak w znak. Nie zmieniać ich.**

### Układ narzędzia LAB 2

Okno LAB 2 ma stały nagłówek (wybór operacji i obraz A), przewijaną część środkową (operandy i parametry) oraz stałą stopkę z przyciskami wykonania i zamknięcia. Lista dodatkowych obrazów i jej odświeżanie są widoczne tylko przy operacjach wieloobrazowych.


### Odbiór LAB 1-2 i widoczność parametrów

Jeśli operacja LAB 2 nie wymaga ustawień, okno ukrywa całą sekcję `Parametry` (bez pustej ramki i tekstu). Warunki formalnego zamknięcia obu laboratoriów: [`docs/engineering/LAB1_LAB2_RELEASE_GATE.md`](docs/engineering/LAB1_LAB2_RELEASE_GATE.md).
