> **HISTORYCZNE / SUPERSEDED** — nie stosować tego planu jako aktualnego źródła wymagań. Obowiązuje `docs/requirements/traceability.md`, `docs/engineering/working-agreement.md`, właściwy PDF i `backlog/backlog.csv`.

# Otwieranie i wyświetlanie obrazu bez cv2

## Goal

Użytkownik wybiera zdjęcie przez „Plik → Otwórz…” lub Ctrl+O i widzi je w głównym oknie.
Anulowanie i błędy nie usuwają poprzedniego obrazu. To jeden wycinek pracy z labu 1.

## Course requirements

- `docs/requirements/lab-01.md`, zadanie 1: odczyt BMP, TIF, PNG, JPG i prezentacja obrazu.
- `docs/requirements/course.md`: menu, monochromatyczne/kolorowe obrazy, NumPy.
- Instrukcja użytkownika: obecnie nie używać `cv2`.
- `docs/architecture/overview.md`: oddzielenie UI, application, domain i infrastructure.

## Constraints

- Python 3.14.5, istniejące NumPy i PySide6, bez nowych zależności i bez importowania cv2.
- Odczyt przez `QImageReader` jest integracją plikową, nie algorytmem przetwarzania obrazu.
- Dane dokumentu: własna tablica `uint8` w szarości `(H, W)`, RGB `(H, W, 3)` lub RGBA `(H, W, 4)`.
- Alfa zachowana; wysokie głębie bitowe odrzucone komunikatem zamiast niejawnej utraty precyzji.
- Wyświetlanie w oryginalnym rozmiarze z przewijaniem. Bez zoomu i pełnego ekranu na tym etapie.
- Jeden widoczny dokument w tym kroku; workspace i jednoczesne podokna pozostają osobnymi zadaniami.
- Bez zapisu, duplikacji i algorytmów kursowych.

## Current state

Ukończono A01–A02. `MainWindow` jest pustym oknem z tytułem „APO”. `bootstrap` uruchamia Qt.
Modele dokumentu i port odczytu są szablonami. Test uruchomienia i zamknięcia działa w subprocessie.
Repozytorium jest czyste przed zmianą. Lokalny Qt potwierdza dostępność czterech wymaganych formatów.

## Design

- `domain/image_document.py`: dokument z tablicą i ścieżką; nazwa i rozmiar z danych dokumentu.
- `application/ports/image_io.py`: Protocol czytnika i wyjątek odczytu, bez typów Qt.
- `application/open_image.py`: przypadek użycia tworzący dokument po poprawnym odczycie.
- `infrastructure/image_io/qt_reader.py`: dekodowanie Qt, jawne RGB/RGBA i padding wierszy,
  kopiowanie do niezależnej tablicy NumPy.
- `ui/image_adapter.py`: adapter tablicy do niezależnego QImage, bez matematycznej transformacji.
- `ui/image_view.py`: QLabel w QScrollArea.
- `ui/main_window.py`: menu, dialog, wywołanie przypadku użycia, prezentacja wyniku lub błędu.
- `bootstrap.py`: połączenie czytnika, przypadku użycia i okna.

Nie wprowadzać globalnego obrazu. Dopiero poprawny odczyt zastępuje dokument i jego prezentację.

## Implementation steps

- [x] Utworzyć dokument, port odczytu i przypadek użycia.
- [x] Odczytać formaty Qt do NumPy z zachowaniem kolorów, szarości, alfa i własności bufora.
- [x] Dodać widok, menu, dialog, anulowanie i komunikat błędu; podłączyć bootstrap.
- [x] Sprawdzić odczyt formatów, nieparzyste szerokości, przezroczystość i nieudany odczyt.
- [x] Sprawdzić akcję GUI, anulowanie, zachowanie poprzedniego dokumentu i cykl życia aplikacji.
- [x] Uaktualnić README i status małych kroków; uruchomić wymagane kontrole.

## Tests and verification

Znane małe pliki RGB/szarości/RGBA: kontrola shape, dtype, kanałów i paddingu. BMP/PNG/TIFF:
dokładne piksele; JPEG: wymiar i tolerancja stratności. Błędy: brak pliku, uszkodzony obraz,
nieobsługiwany format i głębia. GUI przez pytest-qt offscreen: otwarcie z menu, anulowanie i błąd
niezmieniający poprzedniego obrazu. Adapter prezentacji nie może zależeć od żywotności bufora.

Wymagane: `uv run pytest`, `uv run ruff check .`, `uv run ruff format --check .`, `uv run pyright`.
Sprawdzić brak importów cv2 w aplikacji i testach. Offscreen nie zastępuje ręcznej oceny wyglądu.

## Progress

- [x] Sprawdzono instrukcje, architekturę i aktualne moduły.
- [x] Sprawdzono dostępność kodeków Qt bez cv2.
- [x] Ukończono implementację i weryfikację.

## Decisions / deviations

Użytkownik zlecił pełne otwarcie i wyświetlenie, więc ten wycinek obejmuje kilka wcześniejszych
mikrokroków A03–A13; A06 (workspace) pozostaje do późniejszej realizacji.
BMP/TIFF/JPEG korzystają z tego samego czytnika co PNG — bez dodatkowych warstw i bibliotek.
Obsługę 8-bitów, RGBA i odrzucenie wyższej precyzji dokumentujemy jawnie jako decyzję techniczną.

## Result

Działa „Plik → Otwórz…” i Ctrl+O, odczyt PNG/BMP/JPEG/TIFF przez Qt oraz wyświetlenie z przewijaniem.
Dokument posiada niezależną tablicę NumPy, nazwę, ścieżkę i rozmiar. Anulowanie i błąd zachowują
poprzedni obraz. Nie ma importów cv2 w aplikacji ani testach; zależności nie zostały zmienione.
Nie implementowano algorytmów kursowych; dekodowanie plików i konwersja buforów są integracją.

Weryfikacja: 18 testów przeszło; ruff check, ruff format --check i pyright bez błędów.
Sprawdzono również odrzucenie 16-bitowego PNG i TIFF. Testy GUI używają offscreen — nie wykonano
ręcznej oceny wyglądu na pulpicie. Oznaczono A03–A05 i A07–A13 jako wykonane; A06 pozostaje otwarte.
