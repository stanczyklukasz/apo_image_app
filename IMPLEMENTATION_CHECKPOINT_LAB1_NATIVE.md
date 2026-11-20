# LAB 1 — checkpoint implementacyjny z natywnymi oknami (2026-11-20)

**Status: implementacja w kodzie; WYMAGANA WERYFIKACJA GUI NA WINDOWS 11 x64. `v0.1.0` NIEZATWIERDZONE.** Oryginalny `docs/LAB1_APOZ2026_2027.pdf` jest nadrzędny wobec dokumentacji.

## Aktualizacja UX: osobne histogramy kanałów i uproszczony launcher

- Launcher: przycisk otwierania, lista obrazów, menu Plik/Okna/O programie; usunięto duplikaty funkcji dostępnych w ImageWindow.
- Menu ImageWindow: `Analiza` i `Przekształcenia` z nazwami użytkowymi; bez zmiany semantyki operacji.
- Histogram dla szarości **nadal ten sam z progowaniem** (`HistogramWindow` bez modyfikacji); RGB = 3, RGBA = 4 niezależne `ChannelHistogramWindow` z własnym `HistogramPlot`/statystykami, bez generatorów wykresów.
- `LutDialog` pozostaje **bez modyfikacji**. Przy czytaniu RGBA nie gubimy już kanału A przy równych R/G/B.
- W tym checkpointcie **47 testów nie-GUI PASS**, kompilacja PASS; pełne GUI Windows NOT_RUN. Historyczne `44 PASS` poniżej odnosi się do wcześniejszej wersji.

## Wykonane w źródłach

- GUI: minimalistyczny `MainWindow` (launcher: otwieranie/lista/menu Okna), centralny `WindowManager`, systemowe `ImageWindow` (top-level `QMainWindow`), niemodalne okna histogramu, LUT i operacji; nazwy operacji w menu użytkowe. Bootstrap nie używa `QMdiArea`.
- I/O: otwieranie BMP/TIF/PNG/JPG przez OpenCV tylko w adapterze odczytu, zapis przez Qt, duplikacja, kilka obrazów i wyników jednocześnie. Porównanie: układanie siatka/obok siebie/kaskadowo.
- Obraz: `QGraphicsView`, dopasuj (domyślnie), 100%, fullscreen/Esc, zoom procentowy (1–1600%, np. 73%), przyciski i skróty, Ctrl+kółko do powiększania; samo kółko do przewijania; opcjonalny link zoom/pan.
- LAB1 Z2/Z3: ręczne zliczanie 256 poziomów dla szarości/RGB/RGBA, 256 słupków `QPainter` z własną normalizacją, liczba pikseli/średnia/mediana/odch. std./min/max. RGB: trzy niezależne okna R/G/B, RGBA: cztery R/G/B/A; oryginalna tabela LUT bez zmian (RGBA: RGB). Edytowalna kopia LUT (`QAbstractTableModel`), reset, kroki nawigacji ±1/±10/±50. Osobna mapa przekodowań `p→q` (EXTRA). Edycja liczników nie zmienia obrazu.
- LAB1 Z4/Z5: rozciąganie liniowe, selektywna equalizacja wg CDF z wykładu W1, negacja, kwantyzacja 2–256 poziomów, progowanie binarne i odwrotne zachowujące szarości (`p<=t→p, p>t→0`), ręcznie w kodzie bez OpenCV. Próg ustawiany w oknie z widocznym histogramem. Wynik jako nowy dokument, źródło pozostaje bez zmian.
- Długie operacje uruchamiane przez `QThreadPool` / `QRunnable`; GUI nie czeka synchronicznie na wynik. Zamknięcie launchera podczas pracy jest blokowane, zamknięty obraz źródłowy nie otrzyma osieroconego wyniku.
- `O programie`: tytuł i tekst bez zmian; dokładny SHA-256 UTF-8: `ad9a82b46430cc762761ae6f2f48929494879ce71e7e5e227fbd718d330acb0a`.
- Własne obrazy demonstracyjne w `app/tests/fixtures/images` (generator w `scripts/generate_lab1_images.py`).

## Sprawdzone — NIE mylić z testem aplikacji Windows

| Kontrola | Wynik |
|---|---|
| pytest czystych algorytmów, operacji, oprogramowania kontraktów | **44 PASS** |
| `python -m compileall` dla źródeł/testów | **PASS** |
| Pełny pytest | **NOT_RUN** — PySide6 nie jest dostępny w tym środowisku; błędy importu przy kolekcji testów Qt |
| Próba instalacji PySide6 | **NIEUDANA** — niedostępny sieciowy indeks paczek |
| GUI / Windows 11 x64 / HiDPI | **NOT_RUN** |
| ruff, pyright | **NOT_RUN** |
| Gate LAB1, tag `v0.1.0` | **NIEZATWIERDZONE** |

Sprawdzone testy:

```bash
PYTHONPATH=app/src python -m pytest -q app/tests/test_histogram.py app/tests/test_operation_service.py app/tests/test_about_contract.py app/tests/test_manual_policy.py app/tests/unit/algorithms/test_lab1_operations.py
```

## Obowiązkowy następny krok (Codex CLI / Windows 11 x64)

1. `uv sync --group dev`, `uv run pytest -ra`, `uv run ruff check .`, `uv run ruff format --check .`, `uv run pyright`, `uv run apo`.
2. Otwórz po jednym BMP, TIF, PNG, JPG, koloru i szarości; sprawdź zapis, duplikację, niezależne okna źródła i wyniku, zamykanie.
3. Sprawdź Fit, 100%, 73%, F11/Esc, Ctrl+kółko, scroll bez Ctrl, synchronizację zoom/pan, obok siebie i kaskadowo.
4. Sprawdź osobny histogram RGB/mono, rysowanie `QPainter`, statystyki, próg i tworzenie nowego obrazu; LUT edytowalna/odtwarzanie/nawigacja ±1/10/50.
5. Uruchom wszystkie algorytmy na trzech własnych przypadkach testowych; sprawdź, czy źródło i obrazy wynikowe są jednocześnie widoczne, wynik poprawny, zapis możliwy.
6. Test cyklu życia: zamknij narzędzie (obraz zostaje), zamknij obraz (narzędzie znika), anuluj zamknięcie launchera, sprawdź `O programie` z hash.
7. Popraw znalezione problemy, dopiero potem zatwierdź LAB1 przez użytkownika i wydaj `v0.1.0`. **Nie rozpoczynać LAB 2 przed gate LAB 1** bez nowej decyzji.

### Zasady

PDF > wyjaśnienia prowadzącej > nasze dokumenty. OpenCV wyłącznie do dekodowania plików w LAB1. `MainWindow._show_about` jest nienaruszalne. Żadnych fikcyjnych raportów GUI PASS.
