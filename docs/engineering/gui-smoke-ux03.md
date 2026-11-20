# Smoke test UX-03 — launcher, menu, histogramy kanałów

**Status:** DO WYKONANIA na Windows 11 x64 z zainstalowanym PySide6.
**Zakres:** interfejs/organizacja okien. Nie jest to odbiór całego LAB 1.

## Uruchomienie

```powershell
uv sync --group dev
uv run pytest -ra
uv run apo
```

## Scenariusze

1. **Launcher:** widoczny jest przycisk „Otwórz obrazy…”, lista dokumentów oraz menu `Plik`, `Okna`, `O programie`. Nie ma dawnych przycisków Duplikuj/Zapisz/Histogram/LUT/Operacje ani tekstów instruktażowych. Otwórz plik `app/tests/fixtures/images/kanały_rgb.png`; dwuklik na liście aktywuje jego okno.
2. **Menu obrazu:** w oknie obrazu znajdź `Analiza → Histogramy kanałów…` i `Analiza → Tablica LUT…`. Sprawdź `Plik → Zapisz/Zapisz jako`, `Obraz → Duplikuj obraz` i `Widok` z zoomem. Dla obrazu szarego `Przekształcenia` powinny pozwolić na wybór konkretnej operacji; dla RGB pozostają niedostępne (algorytmy LAB1 dla szarości).
3. **RGB:** `Analiza → Histogramy kanałów…` otwiera **trzy równocześnie widoczne, niezależne** okna `Histogram R`, `Histogram G`, `Histogram B`. Każde ma własny wykres QPainter i statystyki, może być przesunięte/zmienione niezależnie. Powtórz polecenie: nie powstają duplikaty. Zamknij tylko R, powtórz polecenie: R wraca, G/B pozostają.
4. **RGBA:** otwórz `app/tests/fixtures/images/kanały_rgba.png`, uruchom histogramy. Oczekiwane **cztery** okna R/G/B/**A**. Histogram alfa w tym pliku ma po **96 pikseli dla każdego poziomu 0–255**. Otwórz LUT: tabela pozostaje z trzema kolumnami R/G/B (plus „Poziom”), bez zmiany dotychczasowej funkcji. Zamknięcie obrazu powinno zamknąć jego cztery histogramy, nie ruszając pozostałych obrazów.
5. **Szarości i progowanie — BEZ ZMIAN:** otwórz `bimodalny.png` i `Analiza → Histogram i progowanie…`. Suwak progu i pole numeryczne sterują znacznikiem na widocznym ręcznym histogramie. Próg 128, wybór binarny: wynik ma osobne okno; analogicznie odwrotne zachowujące szarości. Potwierdź, że źródło nie zmieniło pikseli.
6. **Okna:** w launcherze menu `Okna → Synchronizuj powiększenie i przesuwanie` aktywuje link zoom/pan; `Okna → Ułóż obok siebie / siatka` działa tylko na obrazy, nie przesuwa narzędzi histogramu. Wyłącz synchronizację i sprawdź niezależność zoomu.
7. **„O programie”:** otwórz menu. Tytuł/tekst muszą pozostać dosłownie identyczne z `docs/engineering/about-dialog-immutable.md` (test SHA-256 automatyczny).
8. **Regresja okien:** zamknij narzędzie, obraz ma pozostać; zamknij obraz — powiązane histogramy/LUT/operacje powinny się zamknąć bez błędów i bez wpływu na inne obrazy.

## Raport

Wynik każdego punktu: `PASS`, `FAIL` (z krokami odtworzenia) lub `NOT_RUN`.
Nie oznaczaj całego LAB1 jako ukończonego bez jego osobnego odbioru na Windows.
