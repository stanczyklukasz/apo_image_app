# APO — Algorytmy Przetwarzania Obrazów

Repozytorium aplikacji desktopowej rozwijanej na laboratoriach APO.

## Stack

- Python 3.14.5
- uv
- PySide6
- NumPy
- OpenCV
- pytest
- ruff
- pyright

## Start na Windows

Jeżeli `uv` nie jest jeszcze zainstalowany, zainstaluj go zgodnie z oficjalną instrukcją Astral.
Następnie w PowerShell z katalogu repo:

```powershell
.\scripts\bootstrap.ps1
```

Sprawdzenie template'u:

```powershell
uv run apo
uv run pytest
```

Na świeżym template `uv run apo` tylko potwierdza, że pakiet jest poprawnie spięty. Pierwszym
zadaniem na zajęciach może być stworzenie właściwego bootstrapu PySide6 i głównego okna.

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
