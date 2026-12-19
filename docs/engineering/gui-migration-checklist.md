# Checklista migracji GUI — niezależne okna (UX-02)

## Podstawa

- Status: **wstępnie zaimplementowane w kodzie; Windows 11 x64 GUI QA nieuruchomione.** PDF-y LAB1–6 pozostają nadrzędne.
- Źródła: `AGENTS.md`, ADR-0005, [instrukcja użytkownika](../README.md) i kontrakt `O programie`.
- Bootstrap przełączono na launcher i natywne okna; legacy `DocumentWindow(QMdiSubWindow)` nie jest już używany. Jeśli regresja wystąpi, napraw nowy kod zamiast ukrywać problem.

## Kolejne tickety

1. `GUI-000`: test oryginalnej treści i tytułu „O programie” — nic w nich nie zmieniać.
2. `GUI-001`: `WindowManager`, powiązanie `document_id`, silne referencje, lifecycle.
3. `GUI-002`: prosty `LauncherWindow` z listą otwartych obrazów i globalnymi menu/akcjami.
4. `GUI-003`: osobne, top-level `ImageWindow`; reużywalny ImageCanvas i zoom.
5. `GUI-004`: niemodalne `ToolWindow` histogram/LUT/operacje, jawne ID obrazów.
6. `UX-001`: porównanie 2 okien obok siebie, układ 3–6 i kaskada, opcjonalny link zoom/pan.
7. Po testach: przełącz bootstrap na nowe GUI, wycofaj stare MDI w osobnym ticketcie/PR (konkretny ticket utworzyć wtedy).

## Testy obowiązkowe przed wyłączeniem starego GUI

- `O programie`: równość tytułu, pełnej treści i checksumu.
- Otwórz trzy obrazy i sprawdź trzy top-level okna; osobna geometria, minimalizacja i powrót z launchera.
- Zamknij histogram, obraz trwa. Zamknij obraz, powiązane narzędzia nie powodują błędu.
- Kontrolowana próba zamknięcia launchera z otwartymi dokumentami; anuluj, stan się nie zmienia.
- Aktywuj narzędzie w jednym obrazie, przenieś focus do drugiego, uruchom operację: operandy nadal właściwe.
- Fit, 1:1, Fullscreen+Esc, 73%, Ctrl+wheel vs zwykłe wheel; HiDPI.
- Histogram QPainter i LUT zachowują zgodność LAB1; próg nadal przy widocznym histogramie.
- Windows 11 x64 smoke; status testów oznaczony PASS/FAIL/NOT_RUN, bez zgadywania.

## Reguła odbioru

`GUI-000..004`/`UX-001` są dodatkami jakościowymi, nie nowymi warunkami PDF. Jeśli dawny MDI daje wszystkie wymagane funkcje LAB1, nie opóźniaj `v0.1.0` tylko z powodu migracji. Stany ticketów zmieniać wyłącznie z dowodem wykonania.
