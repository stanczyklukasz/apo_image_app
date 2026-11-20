# Audyt stanu `feat_apo1` (snapshot 2026-11-20)

Audyt statyczny kodu w archiwum `apo_image_app__feat_apo1.zip` i testu histogramu, **bez potwierdzenia pełnego GUI**.

## Ustalenia z kodu

| Obszar | Fakty z repo | Wniosek |
|---|---|---|
| Stack | Python `>=3.14.5,<3.15`, PySide6, NumPy, OpenCV, pytest/pytest-qt, ruff, pyright, uv | Zostaje, pakowanie na Windows sprawdzić osobno |
| Warstwy | `apo.ui`, `application`, `domain`, `algorithms`, `infrastructure` | Dobra podstawa, bez rewrite |
| Odczyt | `OpenCvImageReader`, testowany format uint8 grayscale/RGB/RGBA | Odczyt może pozostać na OpenCV (wyjątek użytkownika) |
| Zapis | QtImageWriter, save/save as | Zachować i testować ze wszystkimi formatami |
| Zarządzanie | `WorkspaceService`: add, select, duplicate, close, save, histogram | Dobrze wydzielony state, rozszerzyć o operation result i multi-view |
| GUI | `MainWindow` + `QMdiArea`, submenu Plik/Obraz; menu Okno obok/kaskadowo zakomentowane | Docelowa migracja do launchera + niezależnych systemowych ImageWindow i ToolWindow; MDI wyłącznie przejściowe |
| Widok | `ImageView(QScrollArea)` z `QLabel/QPixmap` | Brak fit/zoom/fullscreen, wymaga canvas |
| LUT | `LutDialog`, `QTableWidget(256...)`, `NoEditTriggers` | Tabela ma przewijanie, ale **nie ma edycji**, którą PDF wymaga |
| Histogram manualny | `count_histogram()` pętle `(y,x,channel)`, `np.zeros((256,C),int64)` | Dydaktycznie poprawne podejście, ale w gałęzi RGB jest `print(pixels)` w zagnieżdżonej pętli |
| Graficzny histogram | Brak osobnego plot widget w `feat_apo1` | LAB1 z3 brak |
| Statystyki | Brak funkcji mean/median/std z liczników | LAB1 z3 brak |
| Operacje | `algorithms/` zawiera praktycznie tylko `histogram.py` | Główna część LAB1 z4–5 i LAB2–4 przed nami |
| Obrazy testowe | Kilka obrazów `resources/` i testy jednostkowe | Brakuje celowych własnych 3 klas danych LAB1 |
| Automatyzacja | skrypty PowerShell, `AGENTS.md`, `docs/architecture/`, `.agent/plans/` | Można pracować ticketowo w Codex CLI |

## Zweryfikowane testy

```
cd /mnt/data/inspect_feat
PYTHONPATH=app/src pytest -q app/tests/test_histogram.py
................... [100%]
19 passed in 0.06s
```

Nie jest to dowód kompletności LAB1: testy obejmują ręczny histogram, a nie wykres, LUT editing, trzy tryby zoomu i operacje. GUI nie zostało uruchomione: PySide6 nie jest zainstalowane w środowisku audytu.

## POC — co przenieść

`poc_v1/app/src/apo/ui/histogram_dialog.py`:
- `HistogramTableModel(QAbstractTableModel)`: model tabeli danych odczytywanych na żądanie; wymaga adaptacji indeksowania (`poc` kanał-poziom, `feat` poziom-kanał) oraz **rozszerzenia o edycję**.
- `HistogramPlot(QWidget)` i `paintEvent()`: QPainter, ręczne normowanie wysokości. Przenieść ideę i dostosować do zwięzłego API 8 bit / `HistogramResult`.
- `HistogramWorker(QThread)`: wzorzec obliczeń poza UI, ale w docelowej aplikacji lepszy wspólny mechanizm dla wszystkich operacji.
- `ImageView`: logika fit i 100% jako inspiracja, docelowo canvas z dowolną skalą.

Nie przenosić: obowiązku 16-bit, całej starej nawigacji zakładkowej, zależności starej `ImageApplicationService` bez migracji. Docelowy GUI obowiązuje od decyzji UX-02: patrz ADR-0005. Aktualny kod nie zawiera jeszcze `LauncherWindow`, `WindowManager` ani osobnych top-level `ImageWindow`.

## Uwagi o projektach referencyjnych

Zob. [analiza referencji](reference-projects.md). Żaden projekt studencki nie jest dowodem spełnienia aktualnego LAB PDF. Jeden korzysta z `plt.bar`, co koliduje z ręcznym wykresem; drugi ręcznie rysuje histogram na `tkinter.Canvas`, ale jest związany z twardymi ścieżkami Windows i zapisami do `tmp`.

## Długi dług technologiczny — nie robić wszystkiego na starcie

- Mechanizm cache dla histogramu, worker lifecycle, wspólne operacje i pełny ekran są potrzebne przed LAB1 release.
- Light mode, historii undo wielopoziomowej, 16-bit oraz sieciowej współpracy nie realizujemy w pierwszych laboratoriach.
- Zachowanie obecnych testów i portów I/O ma wyższy priorytet niż całkowite przebudowanie projektu.

## Aktualizacja audytu (LAB1_NATIVE, 2026-11-20)

Wcześniejsze opisy `QMdiArea` i niezaimplementowanych algorytmów LAB1 dotyczą **starego kodu**. Obecny bootstrap uruchamia mały launcher i natywne okna systemowe, a moduły `apo.algorithms.point`, `apo.ui.histogram_plot`, `apo.ui.histogram_window`, `apo.ui.lut_dialog`, `apo.ui.window_manager` zawierają implementację LAB1. Pełny status i niedokończone QA: `IMPLEMENTATION_CHECKPOINT_LAB1_NATIVE.md`. Testy GUI Windows nie zostały jeszcze uruchomione.
