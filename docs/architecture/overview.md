# Architektura aplikacji APO

## Decyzja

Stosujemy **pragmatyczną architekturę warstwowo-modułową**, a nie pełne Clean Architecture/DDD.

Powód: projekt jest małą aplikacją desktopową rozwijaną iteracyjnie na laboratoriach. Potrzebujemy
jasnych granic dla UI i algorytmów, ale nie potrzebujemy rozbudowanej infrastruktury wzorców.

## Moduły

```text
apo.ui
  |
  v
apo.application  ------>  apo.algorithms
  |
  v
apo.domain
  ^
  |
apo.infrastructure
```

Diagram pokazuje główne zależności, nie wszystkie importy techniczne.

### `apo.ui`

PySide6: docelowo mały `LauncherWindow` i osobne top-level `ImageWindow` + niemodalne `ToolWindow`, zarządzane przez `WindowManager`; przejściowo obecny `MainWindow/QMdiArea`. Więcej w ADR-0005 i `docs/design/ux-ui-spec.md`.

Odpowiedzialność:

- przyjmowanie akcji użytkownika;
- prezentacja stanu;
- zbieranie parametrów;
- wywołanie use case/application service;
- konwersja danych do prezentacji poprzez dedykowane adaptery.

Nie implementuje algorytmów przetwarzania obrazu.

### `apo.application`

Warstwa przypadków użycia i orkiestracji.

Przykładowe operacje:

- open image;
- save/save as;
- duplicate document;
- run unary image operation;
- run binary/multi-image operation;
- add result as a new `ImageDocument`;
- select active document.

Warstwa ta decyduje *co* wykonać, ale nie zawiera matematycznej implementacji algorytmu.

### `apo.domain`

Mały model stanu aplikacji:

- `ImageDocument`;
- `ImageMetadata`;
- `Workspace`;
- proste enumy/value objects, jeśli okażą się potrzebne.

Nie robimy pełnego DDD. Nie tworzymy agregatów/repository pattern tylko dlatego, że "tak się robi".

### `apo.algorithms`

Najważniejsza granica dydaktyczna projektu.

Zawiera czyste/deterministyczne operacje na `numpy.ndarray` i prostych parametrach. Nie zna Qt,
okien, plików ani workspace.

Proponowany podział:

- `histogram.py`;
- `point/`;
- `arithmetic/`;
- `convolution/`;
- `morphology/`;
- `segmentation/`;
- `features/`.

Nie twórz osobnej klasy dla każdego algorytmu bez potrzeby. Funkcje są naturalnym wyborem dla
stateless transformations.

### `apo.infrastructure`

Adaptery bibliotek i środowiska:

- odczyt/zapis plików;
- ewentualne adaptery OpenCV;
- konwersje formatów, które nie należą do algorytmu kursowego;
- przyszły packaging/system integration.

Porty/interfejsy, jeżeli będą potrzebne, definiujemy po stronie `application/ports`.

## Główna zasada zależności

Kod algorytmu ma być możliwy do przetestowania bez uruchamiania PySide6.

Jeżeli test algorytmu potrzebuje `QApplication`, granica została złamana.

## Model wielodokumentowy

Aplikacja nie jest projektowana wokół jednej globalnej zmiennej `current_image`.

`Workspace` utrzymuje kolekcję dokumentów i aktywny dokument. Operacja przetwarzania domyślnie
tworzy nowy `ImageDocument`, dzięki czemu źródło i wynik mogą pozostać widoczne równocześnie.

## Kiedy dodać więcej abstrakcji

Dodajemy interfejs/Protocol, gdy:

- istnieją co najmniej dwie implementacje; albo
- test potrzebuje stabilnej granicy dla zewnętrznego I/O; albo
- biblioteka zewnętrzna zaczyna przeciekać do application/domain.

Nie tworzymy abstrakcji "na zapas".
