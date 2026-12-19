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
2. **Menu obrazu:** w **LAB 1 → Analiza** znajdź **Histogramy kanałów…** i **Tablica LUT…**. Sprawdź zapis w **Plik**, duplikowanie w **Obraz** i zoom w **Widok**. Operacje przekształcania w LAB 1 są aktywne dla obrazu szarego.
3. **RGB:** **LAB 1 → Analiza → Histogramy kanałów…** otwiera trzy niezależne histogramy R, G i B. Zamknij tylko histogram R i ponów akcję. Sprawdź, czy R wraca, a G i B są użyte ponownie.
4. **RGBA:** otwórz `app/tests/fixtures/images/kanały_rgba.png`, uruchom histogramy. Oczekiwane **cztery** okna R/G/B/**A**. Histogram alfa w tym pliku ma po **96 pikseli dla każdego poziomu 0–255**. Otwórz LUT: tabela pozostaje z trzema kolumnami R/G/B (plus „Poziom”), bez zmiany dotychczasowej funkcji. Zamknięcie obrazu powinno zamknąć jego cztery histogramy, nie ruszając pozostałych obrazów.
5. **Szarości i progowanie:** otwórz `bimodalny.png` i wybierz **Analiza → Histogram i progowanie…**. Ustaw próg 128 suwakiem lub polem numerycznym i wykonaj oba rodzaje progowania. Sprawdź wynik binarny i odwrotny w osobnych oknach oraz porównaj piksele źródła.
6. **Okna:** w launcherze menu `Okna → Synchronizuj powiększenie i przesuwanie` aktywuje link zoom/pan; `Okna → Ułóż obok siebie / siatka` działa tylko na obrazy, nie przesuwa narzędzi histogramu. Wyłącz synchronizację i sprawdź niezależność zoomu.
7. **„O programie”:** otwórz menu. Tytuł/tekst muszą pozostać dosłownie identyczne z `docs/engineering/about-dialog-immutable.md` (test SHA-256 automatyczny).
8. **Układ menu:** przy dwóch otwartych obrazach wybierz **Widok → Układ menu → Menu LAB**. Sprawdź w obu oknach grupy LAB 1–LAB 4 i otwórz histogram z **LAB 1 → Analiza**. Dodaj trzeci obraz i sprawdź jego menu. Przełącz na **Menu ogólne**, uruchom aplikację ponownie i sprawdź, czy wybór został zapamiętany.
8. **Regresja okien:** zamknij narzędzie, obraz ma pozostać; zamknij obraz — powiązane histogramy/LUT/operacje powinny się zamknąć bez błędów i bez wpływu na inne obrazy.

## Raport

Wynik każdego punktu: `PASS`, `FAIL` (z krokami odtworzenia) lub `NOT_RUN`.
Nie oznaczaj całego LAB1 jako ukończonego bez jego osobnego odbioru na Windows.
