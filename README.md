# APO Studio

Aplikacja Windows do otwierania, porównywania i przetwarzania obrazów. Każdy obraz ma własne okno, a wyniki operacji można zapisać osobno.

## Uruchomienie

Zainstaluj [uv](https://docs.astral.sh/uv/) i uruchom polecenia z katalogu projektu. Wersję Pythona określa plik `.python-version`.

```powershell
uv sync --group dev
uv run apo
```

Otwórz obraz w oknie startowym. W jego menu znajdziesz analizę, przekształcenia, filtry i segmentację. Aby porównać źródło z wynikiem, wybierz **Okna → Ułóż obok siebie / siatka** w oknie startowym. Do porównań pikselowych wybierz PNG lub BMP.

- [Instrukcja obsługi i mapa menu](docs/README.md)
- [Protokół prób według formularza LAB5](docs/LAB5_PROTOKOL_TESTOW.md)
- [Dokumentacja wymagań](docs/requirements/README.md)
- [Architektura aplikacji](docs/architecture/overview.md)

## Kontrola projektu

```powershell
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run pyright
```
