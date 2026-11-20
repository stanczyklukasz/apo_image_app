# Definition of Done (DoD), Definition of Ready (DoR), release gate

## Ticket: DoR

- [ ] Znane ID, numer i fragment PDF (punktacja, jeśli dotyczy).
- [ ] Nazwane wejście/wyjście; test akceptacyjny rozpisany przed kodowaniem.
- [ ] Sprawdzono politykę OpenCV według zadania: zakaz LAB1/LAB2 z1, dopuszczenie LAB2 z2–5 na podstawie PDF; LAB3/4 wymagają osobnej oceny.
- [ ] Lista edge cases i błędnych parametrów.
- [ ] Żadne pytanie `DEC-xx` blokujące ticket nie jest otwarte.

## Ticket: DoD

- [ ] Kod algorytmu poza warstwą UI; własne implementacje ręczne tam, gdzie wymagają tego instrukcje; dozwolone wywołania OpenCV z opisem funkcji i źródła zgody.
- [ ] Unit test tiny-matrix, boundary, invalid, non-mutation, dtype.
- [ ] Integracja przez `OperationService`, wynik nowy `ImageDocument`, oryginał bez zmian.
- [ ] GUI umożliwia ustawienie wszystkich wymaganych parametrów.
- [ ] Komunikaty o błędach i dostępność focus/klawiatura.
- [ ] Jeśli zadanie zmienia GUI: zachowany bez zmian tytuł i tekst „O programie” (kontrakt `ABOUT-01`), a okna mają jednoznaczne przypięcie do UUID dokumentów.
- [ ] `uv run pytest`, `uv run ruff check .`, `uv run ruff format --check .`, `uv run pyright` przechodzą; wyjątki zapisane.
- [ ] Dokumentacja: zakres PDF, algorytm, obraz testowy, screenshot jeśli dotyczy.
- [ ] Review potwierdza brak automatycznych operacji zakazanych przez politykę.

## LAB: hard release gate

- [ ] Każdy wymóg danego PDF ma stan `ACCEPTED` w traceability, albo jawny blocker (wtedy **nie wydajemy**).
- [ ] Wszystkie zadania z poprzednich LAB nadal działają, testy regresji zielone.
- [ ] Odpalenie GUI i smoke na Windows, nie tylko testy headless.
- [ ] Prawdziwe obrazy testowe pokrywają wymagane rodzaje i warunki.
- [ ] Changelog, screenshoty, lista znanych niedociągnięć (brak blockerów), numer i tag.
- [ ] Dostępne repo/commit odtworzą wydanie przy `uv sync`.

## Docelowa migracja GUI — osobny gate jakości (nie nowy wymóg PDF)

- [ ] `GUI-000` test porównujący tytuł i pełną treść „O programie” do zamrożonego wzorca.
- [ ] `WindowManager` zarządza referencjami i zamykaniem, bez osieroconych okien/wątków.
- [ ] Każdy obraz jest osobnym oknem systemowym, narzędzia niemodalne, launcher pozostaje funkcjonalny po zminimalizowaniu.
- [ ] Różne aktywne okna nie zmieniają operandów operacji; wybór ID jest jawny.
- [ ] Układanie obok siebie/kaskadowo i synchronizacja (UX-001) działają wyłącznie po świadomym uruchomieniu.
- [ ] Regresja PDF LAB1–N, smoke Windows 11 x64 oraz zmiana bootstrappingu po testach.

## LAB1: dodatkowa twarda checklista

- [ ] Ręczny wykres wysokości słupków (`QPainter`); nie `plt.bar`, nie automatyczny Qt chart.
- [ ] Edytowalna tabela histogramu/LUT z możliwością nawigacji 256 wierszy.
- [ ] Histogram: N, średnia, mediana, odchylenie standardowe i poziomy min/max (wg W1).
- [ ] Progi ustawiane przy **widocznym histogramie**.
- [ ] Wszystkie 3 tryby obrazu: fit, full screen, 1:1.
- [ ] Wiele obrazów widocznych równocześnie, duplikowanie/zapisanie.
- [ ] Operacje LAB1 z2–5 bez gotowych odpowiedników (w tym ręczny wykres), zgodnie z polityką.
