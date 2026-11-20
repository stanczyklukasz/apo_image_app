# APO — Algorytmy Przetwarzania Obrazów

Repozytorium aplikacji desktopowej rozwijanej na laboratoriach APO.

## Stack

- Python 3.14.5 (wersja przypięta w `.python-version`)
- uv
- PySide6
- NumPy
- OpenCV (I/O; LAB2 zad.2–5 dopuszcza algorytmy biblioteczne, LAB1 i LAB2 zad.1 — manualne)
- pytest
- ruff
- pyright


```
uv python install 3.14
uv python pin 3.14; uv lock; uv sync;
uv run apo

```

## Start na Windows

Jeżeli `uv` nie jest jeszcze zainstalowany, zainstaluj go zgodnie z oficjalną instrukcją Astral.
Następnie w PowerShell z katalogu repo:

```powershell
.\scripts\bootstrap.ps1
```

Uruchomienie aplikacji i testów:

```powershell
uv run apo
uv run pytest
```

`uv run apo` otwiera główne okno PySide6. Wybierz **Plik → Otwórz…** lub **Ctrl+O**,
a następnie jeden lub kilka plików PNG, BMP, JPG/JPEG lub TIF/TIFF. Każdy obraz otwiera się
w osobnym podoknie workspace; wcześniejsze zdjęcia pozostają otwarte. Kliknięcie podokna
wybiera aktywne zdjęcie — polecenia z menu dotyczą tego dokumentu. Obrazy mają oryginalny
rozmiar, większe można przewijać. Anulowanie lub błąd nie usuwa otwartych zdjęć.
Program można zamknąć przez **Plik → Zakończ** lub X.

| Polecenie | Skrót / działanie |
| --- | --- |
| Plik → Zapisz | Ctrl+S; zapis do ścieżki aktywnego obrazu; dla kopii wybór nowej nazwy |
| Plik → Zapisz jako… | Ctrl+Shift+S; wybór nazwy i formatu |
| Obraz → Duplikuj | Ctrl+D; niezależna kopia w nowym podoknie, bez ścieżki oryginału |
| Obraz → Wyświetl tablicę LUT… | Przewijana tabela histogramu aktywnego zdjęcia, poziomy 0–255 |
| Plik → Zamknij obraz | Ctrl+W; zamknięcie aktywnego dokumentu |
| Okno → Obok siebie / Kaskadowo | Historycznie planowane, obecnie **niedostępne** (akcje zakomentowane w kodzie); docelowo single/compare/grid |

Workspace jest stanem otwartych obrazów w bieżącym uruchomieniu, nie plikiem projektu.
Zapis dotyczy pojedynczego obrazu. Zamknięcie kopii bez zapisu usuwa ją z workspace.

Tablica LUT pokazuje **liczbę pikseli** dla każdego poziomu: jedną kolumnę dla szarości
lub osobne kolumny R, G i B dla koloru. Liczniki są obliczane od nowa przy otwarciu tabeli,
ręcznie w pętlach po pikselach, poza GUI. Obraz pozostaje bez zmian. Dla RGBA zliczamy RGB
wszystkich pikseli, także przezroczystych; alfa jest pomijana. Tabela ma 256 wierszy i jest
obecnie tylko do odczytu. Edycja została uzgodniona jako modyfikacja **roboczej kopii liczników** z resetem/recalc; drugi widok mapowania jasności jest dodatkową funkcją. W **aktualnym kodzie** edycja nadal NIE jest zaimplementowana — opis decyzji znajduje się w `CHECKPOINT.md`.

Pozycja **O programie** otwiera dialog z informacjami o zajęciach, prowadzącej i autorze,
zgodnie z [wymaganiami menu](docs/requirements/menu_items.md).

Odczyt realizuje `OpenCvImageReader` przez `cv2.imdecode`. Dokument przechowuje
własną tablicę NumPy `uint8`: szarości `(H, W)`, RGB `(H, W, 3)` lub RGBA `(H, W, 4)`.
Przezroczystość PNG jest zachowana. Przy `IMREAD_UNCHANGED` czytnik zwraca orientację
zapisaną w pikselach, bez obracania według EXIF.
Obrazy o głębi większej niż 8 bitów na kanał otrzymują komunikat o nieobsługiwanym wariancie.
Zapis realizuje `QtImageWriter` z PySide6. PNG/BMP/TIFF zachowują piksele szarości/RGB;
JPEG jest formatem stratnym. Obrazy z kanałem alfa zapisuj jako PNG. Odczyt TIFF z alfa
jest obecnie odrzucany, ponieważ sprawdzony kodek OpenCV zmieniał wartości kolorów.
`QSaveFile` zatwierdza plik po poprawnym kodowaniu; nieudany zapis nie zmienia nazwy dokumentu.

`OpenCvImageReader` w `apo.infrastructure.image_io.opencv_reader` jest zgodny
z portem `ImageReader`. Na polecenie użytkownika OpenCV może dekodować pliki; przeliczenia
kursowe nadal muszą być ręczne. Czytnik używa `cv2.imdecode` i jawnych pętli do przekopiowania
kanałów BGR/BGRA na RGB/RGBA, bez `cv2.cvtColor`. Obsługuje ścieżki ze znakami Unicode,
zachowuje szarości i alfa, a błędy oraz wyższą głębię bitową zgłasza jako `ImageReadError`.
Jeśli wszystkie piksele RGB mają równe kanały, ręcznie rozpoznaje szarości i kopiuje wartości
do tablicy 2D, tak jak obecny czytnik Qt; obrazy z kanałem alfa pozostają RGBA.
Przy `IMREAD_UNCHANGED` zwraca orientację zapisaną w pikselach, bez obracania według EXIF
([dokumentacja OpenCV](https://docs.opencv.org/4.13.0/d4/da8/group__imgcodecs.html)).
Czytnik jest podłączony do `OpenImage` i `WorkspaceService` w `bootstrap.py`.
`QtImageReader` pozostaje alternatywnym adapterem i jest objęty wspólnymi testami odczytu.

## Codex

Codex otrzymuje główne reguły z `AGENTS.md`.

Repo zawiera też skills:

- `$implement-course-feature`
- `$implement-manual-algorithm`
- `$build-ui-feature`
- `$review-course-compliance`

Przykładowe prompty:

```text
$build-ui-feature Przygotuj init aplikacji. Dodaj główne okno PySide6 z menu File,
bez implementowania algorytmów. Zachowaj architekturę repo.
```

```text
$implement-manual-algorithm Zaimplementuj histogram i tablicę LUT z lab-01.
Zliczaj piksele jawnie w pętlach. Nie używaj cv2.calcHist, np.histogram ani np.bincount.
Dodaj testy na małych macierzach.
```

```text
$review-course-compliance Sprawdź aktualny diff pod kątem wymagań lab-01 i tego,
czy histogram jest faktycznie policzony ręcznie.
```

## Architektura

Zobacz `docs/architecture/overview.md`.

W skrócie:

```text
ui -> application -> domain
          |
          +-------> algorithms

infrastructure -> application/domain ports
```

Algorytmy pozostają niezależne od GUI.


## Plan rozwoju LAB 1–6

Zobacz [dokumentację i roadmapę APO Studio](docs/PROJECT_PLAN_README.md), [backlog](backlog/backlog.csv), [macierz wymagań](docs/requirements/traceability.md) i [politykę manualną](docs/engineering/algorithm-policy-strict.md). To jest **plan**, kod aplikacji nie został jeszcze zaktualizowany do pełnych wymagań.

## CHECKPOINT 2026-11-20 (ChatGPT / Codex CLI)

Najpierw przeczytaj [`CHECKPOINT.md`](CHECKPOINT.md) i [`docs/engineering/codex-handoff.md`](docs/engineering/codex-handoff.md). Zatwierdzone decyzje: `docs/decisions/decision-log.md`. Paczka jest planem i istniejącym kodem bazowym, a nie implementacją LAB1/LAB2.
