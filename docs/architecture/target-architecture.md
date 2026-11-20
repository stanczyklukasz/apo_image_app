# Docelowa architektura APO Studio — top-level windows

Status: **ACCEPTED design, część LAB1_NATIVE zaimplementowana; GUI Windows nadal wymaga testów**. Kontynuujemy `feat_apo1`; projekt nie jest budowany od zera. Decyzja techniczna `docs/architecture/adr/0005-launcher-native-windows.md` zastępuje wcześniejszy plan wspólnego workspace `single/compare/grid` na `QSplitter`/dockach.

```text
apo.ui
  launcher_window.py             niewielki top-level QMainWindow, globalne menu/lista obrazów
  image_window.py                osobny top-level QMainWindow per ImageDocument
  image_canvas.py                QGraphicsView: Fit/1:1/zoom/pan/fullscreen
  window_manager.py              życie okien, kontekst ID, aktywacja, rozłożenie, sync
  document_list_model.py         lista dokumentów launchera, nie kopiuje pikseli
  tools/histogram_window.py      modeless QWidget/QDialog, statystyki, ręczny QPainter
  tools/lut_window.py            QAbstractTableModel + QTableView, edycja draft
  tools/operation_window.py      walidowane parametry i jawny wybór operandów
  histogram/plot_widget.py       ręczne 256 słupków, własna normalizacja wysokości
  workers/operation_worker.py    bezpieczne uruchomienie w tle, sygnały, cancel

apo.application
  workspace_service.py           jedyne źródło prawdy o dokumentach i ich UUID
  operation_service.py           operacje + wynik jako nowy dokument
  histogram_service.py           liczniki/statystyki/cached draft
  operation_registry.py          katalog operacji i parametry
  ports/image_io.py              porty I/O

apo.domain
  image_document.py, workspace.py, image_spec.py, operation_result.py
  histogram_model.py             SourceHistogramCounts / EditableHistogramDraft / IntensityTransformLUT

apo.algorithms
  histogram.py, statistics.py, point.py, histogram_transforms.py
  arithmetic.py, logic.py, neighborhood.py, convolution.py, median.py, edges.py
  segmentation.py, graphcut.py, morphology.py, skeleton.py
  components.py, features.py, hough.py  # LAB4 wybór nadal otwarty

apo.infrastructure
  image_io/opencv_reader.py      odczyt plików, nie ukryte algorytmy LAB1
  image_io/qt_writer.py          zapis obrazów
  export/csv_exporter.py         cechy LAB4

app/tests
  unit/..., integration/..., ui/..., golden/...
```

**Nazwy plików są propozycją kontraktów, nie raportem istnienia modułów.** `MainWindow`/`QMdiArea` w obecnym kodzie pozostają jako przejściowy adapter do czasu ukończenia migracji.

## Granice i kontrakty

- `ImageDocument` ma niepowtarzalny UUID, `numpy.ndarray` (obsługiwane `uint8`), nazwę/ścieżkę, metadane. Oryginał pozostaje niezmieniony, wyniki to osobne dokumenty.
- `WorkspaceService` przechowuje dokumenty oraz ich aktywne ID. `WindowManager` zarządza **wyłącznie oknami** i ich przypięciem do ID. `WindowManager` nie jest magazynem tablic NumPy.
- `ImageWindow(document_id)` ma lokalny, jawny kontekst; w jego menu wybór operacji nie może odczytywać przypadkowego aktywnego dokumentu z innego okna.
- `ToolWindow(document_id, operation_id?)` może być niemodalne i niezależne od launchera. Trzyma `document_id`, nie silną kopię tablicy obrazu. Wybór wielu operandów jest jawny i walidowany.
- `OperationService.run(operation_id, source_ids, params)` waliduje typy, wymiary, ilość źródeł i parametry, wywołuje dozwolony algorytm, tworzy wynik tylko po sukcesie.
- Domena i algorytmy **nie importują** `PySide6` ani `WindowManager`.
- `QThread`/worker bierze snapshot/tablicę chronioną przed zmianą, emituje postęp i rezultat. `QPixmap`/GUI działa tylko w głównym wątku. Wątki służą responsywności, nie gwarantują przyspieszenia.
- Histogram produkcyjny: ręczna pętla po pikselach, własne normowanie słupków, `QPainter`. `HistogramDraft` odrębny od `SourceHistogramCounts`; dodatkowa LUT `p→q` nie udaje licznika.
- OpenCV: zasady per zadanie według `docs/engineering/algorithm-policy-strict.md`; PDF ma najwyższy priorytet.

## Okna natywne i ich cykl życia

- `LauncherWindow` jest punktem wejścia i utrzymuje dostęp do dokumentów nawet gdy wszystkie `ImageWindow` zostały zamknięte.
- `ImageWindow` to **top-level QMainWindow**, nie `QMdiSubWindow` ani dziecko renderowane wewnątrz launchera. `WindowManager` trzyma silne referencje do otwartych instancji.
- `ToolWindow` to top-level modeless okno. Zamykanie narzędzia nie usuwa dokumentu. Zamykanie dokumentu zamyka/odłącza jego narzędzia i bezpiecznie kończy powiązane zadania.
- Zakończenie launchera z otwartymi dokumentami wymaga kontroli użytkownika. `QApplication.quitOnLastWindowClosed`, zdarzenia `closeEvent`, signal/slot i referencje powinny zapewnić, że przypadkowa utrata ostatniego widoku nie kończy pracy bez decyzji.
- Zarządzanie ułożeniem: systemowa geometria ekranów przez Qt (`QGuiApplication.screens`, `availableGeometry`), układ obok siebie/kaskadowo; synchronizacja zoom/pan w `WindowManager` lub lekkim `ViewLinkController`, z ochroną przed wzajemnym wyzwalaniem sygnałów.
- Sekcja `O programie`: **tekst i tytuł dialogu niezmienne**; historyczne źródło `app/src/apo/ui/main_window.py::_show_about`, kanoniczny checksum w `docs/engineering/about-dialog-immutable.md`. Przeniesienie dostępu do launchera nie oznacza przepisania treści.

## Migracja bez wielkiego refaktoru

1. `GUI-000`: utrwalić kontrakt „O programie” i test regresji (bez zmiany treści).
2. LAB1 może zostać ukończony na istniejącym MDI, jeśli wszystkie wymogi PDF są naprawdę spełnione. Nie zmieniamy celów zaliczeniowych z powodu redesignu.
3. `GUI-001`: `WindowManager` i jego testy na pustej liście, wielu dokumentach, zamykaniu i aktywacji.
4. `GUI-002`: niewielki launcher; `GUI-003`: top-level `ImageWindow` + gotowy `ImageCanvas`; zachować stare serwisy i porty I/O.
5. `GUI-004`: niemodalne narzędzia; później `UX-001`: obok siebie/kaskadowo i synchronizacja widoków.
6. Przełączyć bootstrapping na nowy GUI **dopiero po udanym smoke** na Windows; wtedy usunąć ścieżkę starego MDI w osobnym PR. Nie mieszać migracji z algorytmami LAB2/3/4.

## Rozróżnienie od poprzedniej wersji planu

| Poprzedni cel | Aktualny cel |
|---|---|
| Jedno duże QMainWindow | Małe LauncherWindow + wiele top-level QMainWindow |
| `QSplitter` z 2 obrazami | Dwa systemowe ImageWindow obok siebie |
| Siatka `QGridLayout` | Rozmieszczenie osobnych okien przez WindowManager |
| Histogram jako `QDockWidget` | Osobny niemodalny HistogramToolWindow |
| Centralny panel parametrów | Niezależny OperationToolWindow |
| Zakładki do pracy z obrazami | Lista otwartych obrazów w launcherze |

Więcej: `docs/design/ux-ui-spec.md`, ADR-0005 i `docs/engineering/working-agreement.md`.
