# APO Studio - checkpoint LAB4

## Przejście z LAB3 do LAB4

Użytkownik zaakceptował Otsu (`L3-003`) i zamknął odbiór LAB3
(`L3-013`). Zadanie materiałów demonstracyjnych (`L3-012`) zamknięto,
ponieważ materiały dostarczy prowadząca. Jest to odbiór projektu w
backlogu. Tag `v0.3.0` nie został utworzony.

Użytkownik zamknął LAB4 zad. 1 2026-12-19 i wybrał transformatę Hougha
do zad. 2 w `DEC-08`. Po przeglądzie wróciliśmy do poprawek LAB2.
[Plan LAB4](backlog/lab-04.md)

## Poprawki LAB2 i układania okien po przeglądzie

Układanie wyznacza geometrię całych ramek Windows. LAB2 ma odrębne
akcje wygładzania, wyostrzania, Kirscha i Sobela oraz automatyczną
listę zgodnych operandów. Porównanie Leny po mnożeniu ×4 pokazuje
różnicę ze znakiem, klasyczną lub bezwzględną. Przeszło 328 testów
pełnego pytest i 26 testów natywnego GUI Windows.
[Scenariusz pokazu LAB2](docs/LAB2_JAK_KORZYSTAC.md)

## L4-007–008 — LAB4 zadanie 2

`Lab 4 / Detekcja prostych (Hough)…` przygotowuje Canny i wykrywa
proste według minimalnej liczby głosów. Białe proste i szare krawędzie
są widoczne w nowym obrazie, który można zapisać z menu `Plik`.
Przeszło 21 testów GUI Windows i 292 testy regresji Qt po pominięciu
dwóch znanych plików W2. [Scenariusz pokazu i obraz wzorcowy](docs/LAB4_ZADANIE_2_POKAZ.md)

## L4-001–006 — LAB4 zadanie 1

`Lab 4 / Cechy obiektu…` podświetla wybraną składową albo całą maskę
i od razu pokazuje pole, obwód, cztery współczynniki kształtu i 24
momenty. Przycisk `Zapisz CSV…` eksportuje bieżący pomiar. Sześć
masek PNG i wartości kontrolne są gotowe do demonstracji.
[Scenariusz pokazu](docs/LAB4_ZADANIE_1_POKAZ.md)

Natywne testy Windows zaliczyły 20 przypadków, w tym test tabeli i zapisu
CSV. Regresja Qt offscreen zaliczyła 282 testy po pominięciu dwóch
znanych plików W2. Pełny pytest zatrzymuje się na istniejącym braku
`sharpen_filter` w LAB2. Odczyt CSV przez Excel jest krokiem pokazu.
[Szczegóły pomiaru](backlog/lab-04.md#z1-cechy-obiektu-binarnego--3-pkt)

## L3-011 — szkieletyzacja Zhanga–Suena

Użytkownik zaakceptował `L3-011`.

`Lab 3 / Szkieletyzacja` tworzy osobny szkielet maski 0/1 lub 0/255.
Dwie ręczne fazy usuwają piksele brzegowe grupowo. Izolowany blok 2×2
zachowuje jeden piksel. Natywny smoke Windows zaliczył 19 testów,
a regresja Qt offscreen zaliczyła 255 testów po pominięciu dwóch plików W2.
W sprawdzeniu wszystkich 65 536 masek 4×4 zachowała się liczba składowych
i otworów, a drugie wywołanie dawało tę samą maskę.
[Opis i kryteria odbioru](backlog/lab-03.md#l3-011--szkielet-z-maski-binarnej)

## L3-005–007 — segmentacja GrabCut

Użytkownik zaakceptował `L3-006` i `L3-007`.

Wariant GrabCut przyjęto zgodnie z DEC-06 i przykładem z W3, str. 14.
`Lab 3 / Segmentacja GrabCut…` prowadzi od prostokąta do maski, którą
można poprawić pędzlami obiektu i tła. Wynik to nowy dokument 0/255.
Natywny smoke Windows zaliczył 18 testów, a regresja Qt offscreen
zaliczyła 240 testów po pominięciu dwóch plików W2.
[Plan i odbiór](backlog/lab-03.md#l3-005--kontrakt-graphcut)

## Kirsch i L3-004 — progowanie adaptacyjne

Użytkownik zaakceptował `L3-004`.

`Lab 3 / Progowanie adaptacyjne…` otwiera niemodalny formularz z metodą
średniej lub Gaussa, oknem, parametrem C i polaryzacją. `cv2.adaptiveThreshold`
tworzy maskę w nowym oknie. W LAB2 istniejący wybór kierunku Kirscha
wywołuje `kirsch_filter` oparty na dotychczasowym `cv2.filter2D`.

Automatyczny smoke natywnych okien Windows zaliczył 17 testów. Regresja
Qt offscreen zaliczyła 228 testów po wyłączeniu dwóch plików W2.
W pełnym pytest kolekcja zatrzymuje się teraz na braku `sharpen_filter`.
Test kontraktu GUI W2 nadal wykazuje 15 pozycji wobec oczekiwanych 17.
[LAB3](backlog/lab-03.md#l3-004--próg-adaptacyjny) · [Stan LAB2](docs/LAB2_IMPLEMENTATION_STATUS.md)

## Zakres OpenCV i plan refaktoryzacji

Użytkownik potwierdził, że OpenCV jest dopuszczone od LAB2 zad. 2, w tym
w LAB3 i LAB4. Ręczne algorytmy obowiązują w LAB1 i LAB2 zad. 1.
Migracje dwóch progów (`L3-014`) i Otsu (`L3-015`) są zamknięte po
porównaniu masek i automatycznym smoke Qt na natywnej platformie Windows.
[DEC-10](docs/decisions/decision-log.md) · [Wyniki odbioru](backlog/opencv-refactor.md)

## L3-003 — automatyczny próg Otsu

Na polecenie użytkownika wdrożono `L3-003` przed formalnym odbiorem LAB2.
`Lab 3 / Progowanie Otsu` tworzy maskę 0/255 przez `cv2.threshold` z
`THRESH_OTSU` i umieszcza próg w nazwie wyniku. Automatyczny smoke
Windows potwierdził progi dla dwóch obrazów i zapis PNG. Użytkownik
zaakceptował funkcję `L3-003`.
[Warunki odbioru](backlog/lab-03.md).

## L3-002 — progowanie dwoma progami

Na polecenie użytkownika wdrożono `L3-002` przed formalnym odbiorem LAB2.
`Lab 3 / Progowanie dwoma progami…` otwiera histogram i dwa pola.
`cv2.inRange` tworzy maskę 0/255 z przedziału domkniętego. Test Qt potwierdził
oznaczenia zakresu, walidację, powiązanie ze źródłem i zapis maski PNG.
Użytkownik zaakceptował zadanie. Status `ACCEPTED`.
[Zapis odbioru](backlog/lab-03.md).

## L3-001 — rozciąganie histogramu w zadanym zakresie

Na polecenie użytkownika wdrożono `L3-001` przed formalnym odbiorem LAB2.
`Lab 3 / Rozciąganie histogramu…` otwiera cztery pola zakresu ręcznego
i korzysta z istniejącej LUT. Test Qt offscreen potwierdził walidację, powiązanie
ze źródłem, nowy wynik, oba histogramy oraz zapis i ponowny odczyt PNG.
Użytkownik zaakceptował zadanie. Status `ACCEPTED`.
[Zapis odbioru](backlog/lab-03.md).

## Odbiór LAB3 zad. 3

Użytkownik potwierdził akceptację morfologii przez prowadzącą. Maski 5×5 oraz
erozja, dylacja, otwarcie i zamknięcie mają status `ACCEPTED`
(`L3-008`–`L3-010`). [Dokumentacja morfologii](docs/LAB3_MORFOLOGIA.md).

## Dodatek 2026-11-21 - Lab 3, zadanie 3

Użytkownik jawnie polecił dodać morfologię LAB3 pomimo niezakończonego formalnego
QA LAB2. Dodano `Lab 3 / Morfologia…` w ImageWindow i modalny dialog parametrów.
Na późniejsze jawne polecenie użytkownika erozja, dylacja, otwarcie i zamknięcie
używają OpenCV (`getStructuringElement`, `erode`, `dilate`), z krzyżem/prostokątem 5x5.
Testy używają niezależnego ręcznego wzorca.
Obsługiwane są szarości uint8 i maski 0/1 lub 0/255; źródło nie jest zmieniane,
wynik powstaje w nowym dokumencie przez istniejący worker i OperationService.
Sąsiedzi poza obrazem są pomijani (neutralny brzeg). Stan prac LAB3
opisuje `backlog/lab-03.md`. Dokumentacja morfologii: `docs/LAB3_MORFOLOGIA.md`.
Dialog About, algorytmy LAB1 i działanie LAB2 nie były zmieniane.
Regresja Windows i odbiór wydań są częścią planu wydań.

Sprawdzenie pierwotnej ręcznej implementacji (Windows, Python 3.14.5, PySide6 6.11.2, Qt offscreen):
pełny `uv run pytest` **169 PASS**. Nowe moduły/testy przechodzą Ruff i format.
Pełne kontrole nadal FAIL jak przed zmianą: Ruff **90** zgłoszeń, format **26**
plików, Pyright **27** błędów. Wyniki o braku PySide6 poniżej są historyczne.

Po zamianie morfologii na OpenCV: **34 PASS** dla testów morfologii/GUI/polityki.
Pełny pytest: błąd kolekcji w istniejącym nieśledzonym `test_lab2_w2_review.py`
(brak importowanego `kirsch_filter`). Z pominięciem tego pliku i drugiego
nieśledzonego testu W2 `test_lab2_w2_ui_contract_static.py`: **169 PASS**.
Te pliki LAB2 nie były zmieniane. Ruff/format zmienionego modułu i testów: PASS.
Kontrole całego bieżącego repo: Ruff 91, format 29 plików, Pyright 32 błędy.

**Historyczny stan wydań LAB1 i LAB2.** LAB2 ma zaimplementowane algorytmy i narzędzie GUI. Odbiór Windows i tag `v0.2.0` pozostają otwarte. LAB1 został funkcjonalnie zaakceptowany przez użytkownika, a jego pełny Windows GUI QA pozostaje otwarty.

## Zacznij tutaj (ChatGPT / Codex CLI)

1. Przeczytaj `AGENTS.md` (zakazy OpenCV, ochrona dialogu „O programie”).
2. Przeczytaj oryginalne `docs/LAB2_APOZ2026_2027.pdf` (ma pierwszeństwo), następnie `docs/lectures/AlgorytmyPO-Z-2026_2027_2z4_W2.pdf`.
3. Przeczytaj `docs/LAB2_IMPLEMENTATION_STATUS.md` — konkretne funkcje i jawne interpretacje oraz `docs/engineering/lab2-gui-smoke.md`.
4. Użyj `backlog/backlog.csv` (L2-001..L2-014 mają status implementacji oczekującej na QA, L2-015 nie został zakończony).
5. Wykonaj **pełny test GUI na Windows 11 x64**, w tym 2–5 operandów, filtracje z maskami, medianę, Canny, regresję LAB 1, `ruff`, `pyright`.
6. Dopiero po braku blockerów, zatwierdzonym smoke i decyzji użytkownika rozważ tag `v0.2.0`.

## Korekta UI LAB 2 (2026-11-20)

- **Zatwierdzona zmiana interfejsu, bez zmian algorytmów:** samodzielne menu `Progowanie` usunięto z okien obrazów; narzędzie pozostaje dostępne przez `Analiza / Histogram i progowanie`.
- Dialog LAB 2 nie wyświetla już informacyjnego panelu `help` z uwagami o CV2, zadaniach i implementacji. Zachowano wyłącznie pola potrzebne do uruchomienia operacji oraz macierz maski.
- Checkbox nazwano `Wysycenie (0-255)`, a trzy polityki brzegowe opisano krótkimi nazwami użytkowymi.
- Tekst interfejsu w plikach Python używa zwykłego łącznika `-` zamiast znaków długiej pauzy; treść i tytuł `O programie` pozostają niezmienione.
- **Instrukcja funkcji i parametrów:** `docs/LAB2_JAK_KORZYSTAC.md`.
- Wymagany nadal test GUI na Windows 11; zmiana UI nie stanowi akceptacji releasu.

## Obowiązkowe reguły

- **„O programie” — NIE ZMIENIAĆ ani jednego znaku tytułu/tekstu.** Wzorzec: `docs/engineering/about-dialog-immutable.md`, test: `app/tests/test_about_contract.py`.
- LAB 1: histogram liczony i normowany samodzielnie, rysowany przez `QPainter`, LUT i progowanie pozostają bez zmian.
- LAB 2, zad. 1: własne algorytmy w `algorithms/arithmetic.py`, **bez OpenCV**. LAB 2 zad. 2–5: OpenCV dopuszczone przez instrukcję po z1. Niezależne testy algorytmów w `app/tests/unit/algorithms`.
- GUI: mały launcher, osobne natywne `ImageWindow` i niemodalne narzędzia; `WindowManager` zarządza dokumentami i wynikami.
- Zadania LAB2: arytmetyka 2–5 obrazów, logiczne NOT/AND/OR/XOR i maski 0/1↔0/255, 3 filtry wygładzające, 3 maski Laplasjanu, 2 Sobela, 8 Kirscha, 3 polityki brzegów, mediana 3/5/7/9, Canny.
- Wynik każdej operacji powstaje jako nowy dokument; źródło nigdy nie jest modyfikowane. Operacje 2-obrazowe wymagają zgodności rozmiaru i typu.

## Pliki kodu LAB2

- `app/src/apo/algorithms/arithmetic.py` — manualna arytmetyka z/bez wysycenia oraz różnice;
- `app/src/apo/algorithms/logic.py` — bitowe operacje i konwersje masek;
- `app/src/apo/algorithms/filters.py` — gotowe OpenCV dozwolone w LAB2 zad.3–5, jawne macierze masek i polityki brzegów;
- `app/src/apo/ui/lab2_window.py` — parametry, wybór 1–4 dodatkowych obrazów, maski i brzeg;
- `app/src/apo/ui/image_window.py`, `ui/window_manager.py` — menu, worker, wynik;
- `docs/LAB2_IMPLEMENTATION_STATUS.md` — granice i interpretacje.

## Testy i blocker

- Unit algorytmy LAB2: **10/10 PASS** podczas implementacji.
- Połączone wybrane testy LAB1+2: **51 PASS** podczas implementacji (nie jest to pełny zestaw GUI).
- `python -m compileall app/src/apo`: PASS.
- Pełny `pytest`: **NOT_RUN/ERROR** w tym środowisku — `ModuleNotFoundError: PySide6` podczas kolekcji testów UI/I/O.
- `ruff`, `pyright`, Windows 11 GUI smoke: **NOT_RUN**.
- Z tego powodu **nie deklarujemy zamknięcia release `v0.2.0`**.

## Interpretacje do ewentualnego potwierdzenia

- Bez wysycenia przy sumie N obrazów = uprzednie liniowe zawężenie każdego do `0..floor(255/N)`; nie modulo 256.
- Zwykła różnica `A-B` ujemne obcina do zera (reprezentacja uint8), `|A-B|` bierze moduł.
- 3. maska Laplasjanu: wersja wyostrzająca, centrum 5; pozostałe: 4 i 8 sąsiadów.

## Materiały i historia

- `CHECKPOINT_LAB1_ARCHIVE.md` — poprzedni checkpoint LAB1 (historyczny, nie jest źródłem aktualnego statusu).
- `IMPLEMENTATION_CHECKPOINT_LAB1_NATIVE.md` — szczegóły poprzedniego etapu.
- `docs/engineering/codex-handoff.md` — prompt dla Codex.
- `docs/engineering/lab2-gui-smoke.md` — checklista Windows.
- `docs/requirements/lab-02.md` — kanoniczna matryca zadań i gate.

## Układ okna LAB 2 - poprawka UX (2026-11-20)

- `ui/lab2_window.py`: stała kolejność **Operacja -> Obraz A -> Dodatkowe obrazy (jeśli potrzebne) -> Parametry -> Stopka**.
- Pole z nazwą obrazu źródłowego jest jednowierszowe, ma stałą wysokość i skraca długą nazwę wizualnie. Pełna nazwa jest dostępna jako podpowiedź po najechaniu.
- Odświeżanie listy pojawia się tylko dla operacji, które wymagają kolejnego obrazu: `add_images`, `diff`, `abs_diff`, `and`, `or`, `xor`.
- Przycisk `Wykonaj - nowy obraz` i przycisk `Zamknij` są zawsze w nieruchomej stopce. Parametry mieszczą się w przewijanym środku, a sekcje mają stabilne minimalne wysokości.
- Interfejs zachowuje wszystkie 15 operacji, maski, pola parametrów, zasady walidacji oraz tworzenie nowego wyniku. W algorytmach i oknie `O programie` nie ma zmian.
- Testy bez GUI: 57 PASS. Testy GUI sprawdzające położenie sekcji i widoczność odświeżania dopisano w `app/tests/test_lab2_ui.py`, ale wymagają PySide6 i kontroli na Windows 11.


## Checkpoint UI: ukrywanie pustych parametrów

- `app/src/apo/ui/lab2_window.py` ukrywa całą sekcję `Parametry`, jeśli wybrana operacja nie ma ustawień, zamiast pokazywać `Brak dodatkowych parametrów`.
- Wybór innych obrazów pozostaje widoczny dla operacji wymagających operandów, niezależnie od parametrów.
- Testy algorytmiczne i kontrolne bez PySide6: **66 PASS**. Kompilacja źródeł: PASS. Testy GUI Windows pozostają do wykonania.
- Główna lista warunków odbioru obu laboratoriów: `docs/engineering/LAB1_LAB2_RELEASE_GATE.md`. LAB1 funkcjonalnie ukończony, LAB2 w fazie końcowej weryfikacji, brak formalnego tagu.
- Nie zmieniono algorytmów ani tekstu/tytułu `O programie`.
