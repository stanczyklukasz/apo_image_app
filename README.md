# APO — Algorytmy Przetwarzania Obrazów

Repozytorium aplikacji desktopowej rozwijanej na laboratoriach APO.

## Stack

- Python 3.14.5 (wersja przypięta w `.python-version`)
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

Uruchomienie aplikacji i testów:

```powershell
uv run apo
uv run pytest
```

`uv run apo` otwiera puste główne okno PySide6. Można je zamknąć przyciskiem X.
Menu i obsługa obrazów powstaną w kolejnych krokach planu laboratorium 1.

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
