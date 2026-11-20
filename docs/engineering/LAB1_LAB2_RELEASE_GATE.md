# Odbiór LAB 1 i LAB 2 - bramki do zamknięcia

## Źródła

- `docs/LAB1_APOZ2026_2027.pdf` (zadania 1-5, max 11 pkt)
- `docs/LAB2_APOZ2026_2027.pdf` (zadania 1-5, max 9,5 pkt)
- `docs/engineering/gui-smoke-ux03.md` i `docs/engineering/lab2-gui-smoke.md`

## Aktualna ocena po audycie kodu

W kodzie są implementacje odpowiadające wszystkim pięciu zadaniom LAB 1 i wszystkim pięciu zadaniom LAB 2. To stwierdzenie oznacza **obecność funkcji w kodzie**, nie potwierdza pełnej poprawności wszystkich wariantów ani odbioru GUI.

- LAB 1: pliki BMP/TIF/PNG/JPG, odczyt/zapis/duplikacja, osobne okna, fit/100%/full screen; edytowalna LUT; ręczne histogramy/statystyki; liniowe rozciąganie i equalizacja; negacja, kwantyzacja, progowanie przy histogramie.
- LAB 2: bez-OpenCV arytmetyka; logika bitowa/konwersje masek; wybór 3 masek wygładzających, 3 laplasjanowych, 2 Sobela, 8 Kirscha i 3 strategii brzegowych; mediana 3/5/7/9; Canny.
- Obie instrukcje wymagają własnych danych/obrazów do testów. Pliki demonstracyjne są dołączone, ale należy je faktycznie wykorzystać do próby i zapisać wyniki.

## Warunki konieczne przed oznaczeniem obu laboratoriów jako odebrane

1. [ ] **Testy na Windows 11**: `uv sync --group dev`, `uv run pytest -ra`, `uv run ruff check .`, `uv run ruff format --check .`, `uv run pyright`. Napraw błędy przed tagiem wydania. Jeśli narzędzie nie jest dostępne, zanotuj to w protokole.
2. [ ] **Ręczny smoke test LAB 1** z `docs/engineering/gui-smoke-ux03.md`, w tym pełny ekran, 100%, dopasowanie, LUT i edycja, 256 ręcznie normalizowanych słupków oraz osobne okna RGB/RGBA.
3. [ ] **Ręczny smoke test LAB 2** z `docs/engineering/lab2-gui-smoke.md`, w tym 2-5 operandów, walidacja wymiarów/typów, wszystkie maski, wybór brzegów, mediana 3/5/7/9, Canny i nowe zachowanie pustej sekcji `Parametry`.
4. [ ] **Zapis i ponowny odczyt wyników**: zapisz wynik operacji w formacie obsługiwanym przez aplikację, ponownie otwórz i zweryfikuj piksele. Sprawdź niezmienność oryginału.
5. [ ] **Zrzuty ekranu i przykłady**: dla LAB 1 przygotuj obrazy dwumodalne, o wąskiej tonacji i pełnym zakresie; dla LAB 2 - własne obrazy monochromatyczne/binarne, operacje 2-5 obrazów i przykłady trzech brzegów. Opisz obserwowane wyniki.
6. [ ] **Ochrona `O programie`**: test `test_about_contract.py` oraz wzrokowa kontrola w GUI. Nie zmieniać tekstu/tytułu.
7. [ ] **Decyzja odbiorowa**: zanotuj wersję systemu, liczbę testów PASS/FAIL, ewentualne odstępstwa oraz tagi Git `v0.1.0` i `v0.2.0` po wyeliminowaniu blockerów.

## Ryzyka interpretacyjne, niekoniecznie blockery

- W arytmetyce `A - B` ujemne wartości wynikowe są obcinane do 0; bez wysycenia dla sumy N obrazów każdy operand jest uprzednio zawężany do 0..floor(255/N). Zachowania są jawne w implementacji i powinny dać się wyjaśnić prowadzącej.
- LAB 1 nie nakazuje osobnych okien histogramów kanałów; zostało to dodane zgodnie z oczekiwaniem użytkownika. LUT dla RGBA prezentuje trzy kanały RGB, podczas gdy histogramy są czterokanałowe; nie jest to blocker tekstu LAB 1, ale warto sprawdzić oczekiwanie prowadzącej.
- Pełnych testów GUI nie można uruchomić w środowisku, w którym nie ma PySide6. Dotychczasowe testy jednostkowe nie zastępują manualnego odbioru na Windows.

## Stan na moment checkpointu

- Poprawka widoczności `Parametry`: zaimplementowana; test GUI dopisany, czeka na PySide6.
- Testy niezależne od PySide6: **66 PASS** w aktualnym środowisku; `compileall` PASS.
- **Nie oznaczać wersji za formalnie wydaną bez powyższej checklisty.**
