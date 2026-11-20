# Docelowa architektura APO Studio

Wariant: pragmatyczna architektura warstwowa, ewolucja `feat_apo1` zamiast przepisywania całości.

```
apo.ui
  main_window.py                QMainWindow, menu, dock widgets, status
  workspace_view.py             tryb single/compare/grid
  document_browser.py           otwarte obrazy
  image_canvas.py               zoom/pan/fit/fullscreen (QGraphicsView)
  histogram/plot_widget.py      samodzielne rysowanie słupków przez QPainter
  histogram/table_model.py      edytowalny QAbstractTableModel
  panels/operation_panel.py     formularze parametrów / walidacja
  dialogs/...                  niewielkie dialogi, nie algorytmy
  workers/operation_worker.py   kolejka, sygnały postępu/błędów

apo.application
  workspace_service.py         open/save/duplicate/select/close, rejestr dokumentów
  operation_service.py         walidacja use case, zapis wyniku jako nowy dokument
  histogram_service.py         snapshot histogramu, statystyk i roboczego LUT
  operation_registry.py        katalog dozwolonych akcji / input schema
  ports/image_io.py            interfejs odczytu/zapisu

apo.domain
  image_document.py            dane i tożsamość obrazu
  workspace.py                 dokumenty i aktywne ID
  image_spec.py                shape, dtype, format, modality
  operation_result.py          wynik + metadane + wyjaśnienie
  histogram_model.py           liczniki histogramu vs LUT przekodowań

apo.algorithms
  histogram.py, statistics.py
  point.py, histogram_transforms.py
  arithmetic.py, logic.py
  neighborhood.py, convolution.py, median.py, edges.py
  segmentation.py, graphcut.py, morphology.py, skeleton.py
  components.py, features.py, hough.py

apo.infrastructure
  image_io/opencv_reader.py    tylko dekodowanie
  image_io/qt_writer.py        zapis
  export/csv_exporter.py       wyniki LAB4 do UTF-8 CSV z separatorem

app/tests
  unit/algorithms/...         macierze ręcznie sprawdzalne
  integration/...             operacje i workspace
  ui/...                      pytest-qt, testy akcji
  golden/...                  obrazy i wyniki wzorcowe (kontrolowane)
```

## Kontrakty

- `ImageDocument`: `UUID`, `np.ndarray uint8` (`H,W` albo `H,W,3/4`), `path`, `display_name`, opcjonalnie `source_ids`, `operation` i `params`.
- Wersje RGB/RGBA są reprezentowane kanonicznie w RGB, nie BGR; większość LAB1–4 przetwarza obrazy **monochromatyczne**. Błąd wejścia kolorowego ma być czytelny albo jawnie uruchamiana osobna operacja konwersji z jasną informacją, że nie jest algorytmem zaliczeniowym.
- `OperationSpec`: ID operacji, nazwa, minimum/maksimum operandów, akceptowane typy, parametry, walidator.
- `OperationService.run(operation_id, source_ids, params)` sprawdza kontrakt, kopiuje/utrwala snapshot wejść, kieruje obliczenie do `algorithms`, tworzy nowy dokument po sukcesie.
- `HistogramResult`: counts [256,C], kanały, N, statystyki; oryginalne dane z obliczenia są niemutowalne. Roboczy edytowalny `HistogramDraft` ma osobną tożsamość i flagę `modified`.
- Wszystkie błędy użytkownika są wynikiem walidacji, nie tracebackiem w GUI.

## Wątkowanie i cykl życia

- `QThread`/worker-object: `started`, `progress`, `result`, `failed`, `finished`. GUI pozostaje wyłącznie w wątku głównym.
- Worker otrzymuje snapshot danych (albo chroniony niemutowalny odczyt), a nie bezpośredni `QPixmap` / `QWidget`.
- Komunikaty postępu aktualizować ograniczoną częstotliwością; wyłączać konfliktujące akcje dla danego dokumentu podczas operacji.
- `Cancel` to sygnał do bezpiecznego zatrzymania na granicy pętli; przerwane obliczenie **nie tworzy niekompletnego dokumentu**.
- `QThread` poprawia responsywność, nie jest obietnicą równoległego przyspieszenia CPU; Python GIL, koszty kopiowania i wielkość obrazu są ryzykiem do pomiaru.

## Wydajność

- Pętle jawne są dydaktyczne, ale mogą być wolne: użyj profili i metryk czasu, nie omijaj algorytmu „magicznym” `cv2`.
- Dla wrażliwych globalnych operacji testuj małe i umiarkowane obrazy; ROI i ograniczona rozdzielczość w kosztownym GraphCut mogą być opcją, lecz nie mogą maskować wymaganej funkcjonalności.
- Cache histogramu per `document_id` i wersja pikseli; nie przeliczaj po samym zoom/pan.
- Oddziel rozdzielczość danych od rozdzielczości wyświetlania.

## Migracja interfejsu (bez big bang)

1. Dodać `ImageCanvas` i testy skali, zachować istniejący `QMdiArea` do czasu gotowości nowego workspace.
2. Dodać `WorkspaceView` za abstrakcją widoku dokumentów; istniejący `WorkspaceService` zostaje.
3. Zaimplementować pasek dokumentów i `single`, następnie `compare`, `grid`, a dopiero po testach usunąć lub odłączyć MDI.
4. Podłączyć histogram dokowany i edytowalny model.
5. Rozbudowywać operacje według LAB bez przenoszenia logiki do widgetów.

## Decyzje techniczne do zapisu jako ADR

- ADR-0005: `QGraphicsView` jako canvas + 3 tryby workspace.
- ADR-0006: histogram własnoręcznie rysowany, źródło danych manualne.
- ADR-0007: `HistogramCounts` oddzielony od `IntensityMapLUT`.
- ADR-0008: worker-object i bezpieczne zakończenie.
- ADR-0009: format i definicje wektora cech/obwodu.
- ADR-0010: GraphCut/GrabCut — wybrana metoda i plan obliczeniowy.
- ADR-0011: wybór narzędzia pakującego po teście zgodności Pythona/PySide6.

## Zasada ograniczenia zmian

Nie refaktorować całego repo bez potrzeby. Każde zadanie: jeden algorytm + testy + podstawowa integracja + dokumentacja. W PR nie łączyć zmian UI, arytmetyki i przebudowy I/O bez związku z zadaniem.
