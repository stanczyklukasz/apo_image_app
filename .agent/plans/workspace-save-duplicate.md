# Workspace, zapis i duplikowanie obrazów

## Goal

Kilka obrazów pozostaje otwartych w osobnych podoknach. Użytkownik wybiera aktywny dokument,
zapisuje go lub zapisuje pod nową nazwą, duplikuje i zamyka pojedynczy widok.
Użytkownik doprecyzował: „context” to aktywne zdjęcie dla poleceń z menu, bez menu pod PPM.

## Course requirements

- `docs/requirements/lab-01.md`, zadanie 1: zapis, duplikacja, wiele obrazów równocześnie.
- `docs/requirements/course.md`: aktywne dokumenty, Save As, źródło i wynik bez zmiany źródła.
- `docs/requirements/menu_items.md`: menu Plik i istniejący Dialog-001.
- Użytkownik dopuszcza cv2 do odczytu; przeliczenia kursowe pozostają ręczne.

## Constraints

- Python 3.14.5, istniejące NumPy i PySide6; bez nowych zależności.
- UI nie implementuje algorytmów i nie wywołuje czytników/pisarzy bezpośrednio.
- Kopia dokumentu ma własną pamięć i nie posiada ścieżki oryginału.
- Zapis nie zmienia pikseli w pamięci. Ścieżka/nazwa aktualizowane dopiero po sukcesie.
- BMP/JPEG/TIFF/PNG dla szarości i RGB; alfa zachowana w PNG.
  Dla RGBA inne formaty odrzucone zamiast zmiany pikseli/przezroczystości.
- Zapis przez Qt jako integracja I/O; gotowe przeliczenia OpenCV nadal niedozwolone.
- Zapis pliku przez QSaveFile chroni istniejący plik przed niedokończonym zapisem.
- Brak utrwalania całej sesji workspace na dysku, zoomu, histogramów i operacji punktowych.

## Current state

Stan wyjściowy: GUI pokazuje jeden obraz, kolejne otwarcie go zastępuje. Dokument jest niemutowalny i zawsze
ma ścieżkę. Workspace to szablon. Czytniki Qt i OpenCV są gotowe; bootstrap używa Qt.
Istnieje menu O programie i 37 testów. Użytkownik ma własne zmiany w indeksie — zachować je.

## Design

- Dokument: stabilne UUID, opcjonalna ścieżka i nazwa robocza kopii.
- Workspace: kolekcja dokumentów i aktywny identyfikator, bez Qt.
- Application: `WorkspaceService` łączy otwieranie, wybór, zamykanie, kopiowanie i zapis.
- Port `ImageWriter` i `ImageWriteError`; `QtImageWriter` koduje bufory NumPy i zapisuje atomowo.
- GUI: `QMdiArea`, podokna dokumentów, menu Plik/Obraz/Okno. Akcje dotyczą aktywnego dokumentu.
- Bootstrap: przygotowany `OpenCvImageReader`, istniejący `OpenImage`, nowy writer i service.
- Wybór docelowego dokumentu utrzymany podczas dialogu zapisu; zamknięcie usuwa właściwe UUID.

## Implementation steps

- [x] Rozszerzyć dokument i zaimplementować model workspace.
- [x] Dodać port zapisu, writer Qt i przypadki użycia workspace.
- [x] Wprowadzić podokna, wybór aktywnego obrazu i zamykanie bez utraty innych dokumentów.
- [x] Dodać menu zapisu/Save As/duplikacji oraz uzgodnione zachowanie kontekstu.
- [x] Podłączyć reader cv2; opisać różnicę EXIF względem Qt.
- [x] Sprawdzić niezależność kopii, zapis formatów, błędy i zachowanie GUI z wieloma obrazami.
- [x] Zaktualizować dokumentację i checklistę małych kroków; uruchomić wymagane kontrole.

## Tests and verification

Domain/application: niezależna pamięć kopii, ścieżka kopii None, wybór/zamknięcie aktywnego,
ścieżka i piksele bez zmian po nieudanym zapisie. I/O: ręcznie znane macierze szarości/RGB/RGBA,
odczyt zapisanych PNG/BMP/TIFF, tolerancja JPEG, Unicode, brak utraty starego pliku przy błędzie.
GUI offscreen: dwa podokna, wybór A/B, zapis właściwego dokumentu, kopia, anulowanie,
nieudany zapis, zamknięcie jednego/ostatniego i stan dostępności akcji.

`uv run pytest`, `uv run ruff check .`, `uv run ruff format --check .`, `uv run pyright`.
Offscreen nie zastępuje ręcznej oceny rozmieszczenia na pulpicie.

## Progress

- [x] Przeczytano aktualne moduły, wymagania i instrukcje.
- [x] Zapytano o znaczenie niedokończonego fragmentu dotyczącego kontekstu.
- [x] Użytkownik wybrał aktywne zdjęcie jako kontekst i potwierdził podłączenie OpenCV.
- [x] Implementacja i weryfikacja ukończone.

## Decisions / deviations

Zlecenie obejmuje kilka mikrokroków A06 i A14–A23. Jeden workspace utrzymuje kolekcję obrazów;
nie dodajemy systemu projektów/sesji bez osobnego wymagania. CV2 dekoduje obrazy zgodnie
z wcześniejszą zapowiedzią użycia readera w następnym kroku; Qt zapisuje pliki.

Test zapisu półprzezroczystego TIFF przez Qt i odczytu przez cv2 pokazał zmianę czerwieni
255→128 przy alfa=128. Z tego powodu RGBA zapisujemy tylko w PNG; TIFF pozostaje dostępny
dla szarości/RGB. Nie maskujemy tej zmiany tolerancją testu ani modyfikacją danych źródłowych.
Czytnik cv2 odrzuca również wejściowe TIFF z alfa; nie przekazuje zmienionych wartości do
późniejszych algorytmów. PNG z alfa przechodzi test dokładnego zapisu i ponownego odczytu.
Zachowano równoległą edycję użytkownika w treści „O programie” i jego zmiany w indeksie.
Usunięto tylko błędy formatowania istniejących modułów wykorzystywanych przez ten wycinek.

## Result

Ukończono A06 i A14–A23. Dokumenty mają stabilne identyfikatory, osobne podokna i tablice
NumPy uint8. Kliknięcie widoku wybiera kontekst poleceń. Otwieranie obsługuje wiele plików,
duplikacja tworzy własny bufor bez ścieżki źródła, a zapis/Save As aktualizują metadane
dopiero po sukcesie. Zamykanie jednego lub ostatniego dokumentu aktualizuje wybór i akcje.
GUI korzysta już z OpenCvImageReader; writer Qt pozostaje odseparowany od UI i algorytmów.
Nie dodano algorytmów kursowych ani gotowych przeliczeń OpenCV.

68 testów przeszło; ruff check, ruff format --check i pyright bez błędów. Sprawdzono rzeczywiste
kliknięcie w widok, dokładne piksele formatów bezstratnych, tolerancję JPEG, niezależność kopii,
ochronę istniejącego pliku przy błędzie kodera, wybór ścieżki kopii i zamykanie podokien.
Testy GUI wykonano offscreen; nie przeprowadzono ręcznej oceny wyglądu na pulpicie.
Ograniczenia: 8-bitów na kanał, RGBA zapis tylko PNG, TIFF z alfa nieobsługiwany,
workspace bez utrwalania sesji i bez ostrzeżeń o zamknięciu niezapisanej kopii.
