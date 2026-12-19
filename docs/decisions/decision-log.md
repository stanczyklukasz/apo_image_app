# Dziennik decyzji — checkpoint 2026-11-20

`ACCEPTED` oznacza zatwierdzone rozwiązanie projektowe, a **nie** gotowy kod. Dokument uzupełnia `open-questions.md`.

| ID | Status | Decyzja | Źródło / charakter |
|---|---|---|---|
| DEC-01 | ACCEPTED | Dwa modele LUT: edytowalna kopia liczników histogramu (obowiązkowa) oraz mapa jasności `p→q` stosowana do nowego obrazu (extra). Edycja histogramu nie zmienia źródła; zmiana wykresu ma jawny napis „dane robocze”. | LAB1 zad.2 + W1 str.4–5,9, decyzja użytkownika o zamknięciu planu |
| DEC-02 | ACCEPTED | Progowanie odwrotne zachowujące szarości: `p <= t ? p : 0`. Granica `t` włącznie po stronie zachowującej szarość; sterowanie przy widocznym histogramie. | Decyzja użytkownika, PDF nie podaje równania |
| DEC-04 | ACCEPTED | Różnica LAB2 zachowuje znak w obliczeniach. Domyślna prezentacja w oknie stosuje `(A - B + 256) // 2` z zerem na poziomie 128. Dostępne są też wynik z przycięciem i różnica bezwzględna. | Konwencja prezentacji dla porównania Leny po mnożeniu |
| DEC-05 | ACCEPTED | Wyostrzanie stosuje trzy maski W2. Odpowiedź Laplasjanu ze znakiem jest dodawana do oryginału, a suma ograniczana do 0..255. | LAB2 zad. 3 i W2 str. 2 |
| DEC-09 | ACCEPTED (OS/termin) | Windows 11 x64; deadline LAB1 i LAB2: 2026-11-20 23:00 Europe/Warsaw. | Decyzja użytkownika |
| DEC-06 | ACCEPTED | Segmentację grafową LAB3 realizujemy jako GrabCut według W3. Prostokąt inicjuje pierwszą maskę, a pędzle obiektu i tła pozwalają poprawić cztery klasy przed ponownym obliczeniem. | Informacja użytkownika o dopuszczeniu wariantu, W3 str. 13–14 |
| DEC-07 | ACCEPTED | LAB4 zad. 1 mierzy jedną 8-spójną składową albo całą maskę. Stosuje momenty OpenCV do rzędu 3, pole pikselowe, obwód po odsłoniętych bokach pikseli i otoczkę wypukłą ich kwadratów. | Konwencja projektu. LAB4 zad. 1, W3 str. 9–12 i W4 str. 4 |
| DEC-08 | ACCEPTED | LAB4 zad. 2 realizujemy jako detekcję prostych standardową transformatą Hougha. Jedna akcja przygotowuje krawędzie przez Canny, pozwala ustawić minimalną liczbę głosów i otwiera wynik w osobnym oknie. | PDF LAB4 zad. 2 i wybór użytkownika |
| DEC-10 | ACCEPTED | Algorytmy LAB1 i LAB2 zad. 1 są ręczne. OpenCV dopuszczone od LAB2 zad. 2, w tym w LAB3 i LAB4. Integracja przy odczycie plików jest dozwolona. | PDF LAB1 i LAB2 (str. 1), doprecyzowanie użytkownika |
| DEC-11 | ACCEPTED | Domyślny dark mode; light mode jako extra, nie blokuje releasu. | Decyzja użytkownika |
| UX-01 | ACCEPTED | Fit, 100%, fullscreen, przyciski i skróty +/- , dowolna skala %, Ctrl+wheel, samo wheel = scroll; wiele widocznych obrazów obowiązkowe. Dla pary okien systemowych synchronizacja zoom/pan jest dodatkiem UX-001. | LAB1 zad.1 + rozszerzenia użytkownika |
| UX-02 | ACCEPTED (TARGET, nie wdrożone) | Docelowy UI: mały launcher, niezależne top-level ImageWindow per dokument, niemodalne ToolWindow i WindowManager. Porównanie/siatka przez ustawienie okien na pulpicie. Bez jednego dużego QSplitter/QTabWidget/dock workspace. Przejściowo obecne MDI może zapewniać LAB1 minimum. | Jawna decyzja użytkownika, ADR-0005 |
| UX-03 | ACCEPTED / IMPLEMENTED IN CODE, GUI QA PENDING | Minimalny launcher (Otwórz + lista + podstawowe menu). Nazwy menu okna obrazu funkcjonalne. Szarości: niezmieniony histogram z progowaniem. RGB: 3 osobne niemodalne histogramy; RGBA: 4 (z alfa). LUT bez zmian. | Zatwierdzona rozmowa z użytkownikiem; EXTRA GUI ponad PDF |
| UX-04 | ACCEPTED | Domyślny układ grupuje operacje według funkcji. Widok → Układ menu umożliwia przejście do grup LAB 1–LAB 4. Wybór dotyczy wszystkich okien obrazów i jest zapisany w preferencjach aplikacji. | Decyzja użytkownika |
| ABOUT-01 | ACCEPTED / IMMUTABLE | **NIGDY nie zmieniaj tytułu ani tekstu „O programie”**. Dokładny tekst i jego SHA-256 zdefiniowano w `docs/engineering/about-dialog-immutable.md`; GUI-000 ma dodać test. | Jawna decyzja użytkownika |
| REL-01 | ACCEPTED | Release osobno dla LAB1, LAB2, LAB3 itd.; nie zaczynać zakresu LAB N+1 przed zamknięciem LAB N. Extra nie blokują gate. | Decyzja użytkownika |
| SCOPE-01 | ACCEPTED | Brak 16-bit bez wymogu z PDF; Git repo oparte na `feat_apo1`. | Decyzja użytkownika |

## Wciąż otwarte / celowo nieustalone

- **DEC-03:** dokładne przekształcenie operandów w trybie „bez wysycenia” LAB2. PDF podaje przykład zakresu 1–127, ale nie narzuca jednej uniwersalnej metody dla 2–5 obrazów.

## Odbiór LAB4 zadanie 1 (2026-12-19)

Użytkownik zdecydował o zamknięciu zadania 1 w projekcie. Tickety
`L4-001`–`L4-006` mają status `ACCEPTED`. Pomiary oraz zapis i zawartość
CSV sprawdzono automatycznie. Import w Excelu jest krokiem pokazu.
[Scenariusz pokazu](../LAB4_ZADANIE_1_POKAZ.md)

## LAB3 zadanie 3 - decyzje implementacyjne (2026-11-21)

Użytkownik jawnie polecił wdrożyć zadanie 3 LAB3 przed formalnym odbiorem LAB2
i dodać menu `Lab 3` z modalnym oknem parametrów. Zgoda dotyczy morfologii;
nie oznacza odbioru LAB2 ani realizacji pozostałych zadań LAB3.
Przyjęto ręczne minimum/maksimum dla szarości uint8 (obejmuje maski binarne),
elementy 5x5 krzyż/prostokąt z centrum (2, 2), pomijanie sąsiadów poza obrazem
(neutralne 255 dla erozji i 0 dla dylacji). Szczegóły zakresu szarości i brzegu
są decyzjami implementacji, nie dodatkowymi wymaganiami PDF.
Modalność dotyczy okna źródłowego; dialog zamyka się po wysłaniu zadania do workera.
Opis i testy: `docs/LAB3_MORFOLOGIA.md`.

### Zmiana: OpenCV dla morfologii na polecenie użytkownika

Użytkownik następnie jawnie polecił: „zamiien implementacje morphology.py aby
korzystac z cv”. Ta zgoda zastępuje wcześniejszą decyzję o ręcznej implementacji
wyłącznie dla LAB3 zad.3. Używane API: `cv2.getStructuringElement`, `cv2.erode`,
`cv2.dilate`; otwarcie i zamknięcie są ich złożeniami. Zachowano maski 5x5,
anchor (2, 2), pojedynczą iterację oraz neutralny brzeg 255/0. Testy porównują
wyniki z niezależnym ręcznym wzorcem.

### Zakres OpenCV od LAB2 zad. 2

Użytkownik doprecyzował, że polecenie „Użyć OpenCV” z PDF LAB2 obejmuje
zadania od LAB2 zad. 2 oraz całe LAB3 i LAB4. LAB1 i LAB2 zad. 1
zachowują ręczne algorytmy. Decyzja o bibliotece pozwala uprościć kod
progowania oraz przyszłą analizę obiektów. GrabCut w LAB3 opisuje
DEC-06. [Plan prac](../../backlog/opencv-refactor.md)

### Odbiór morfologii

Użytkownik potwierdził akceptację prowadzącej dla działającej morfologii
LAB3 zad. 3. Tickety `L3-008`–`L3-010` są zamknięte ze statusem `ACCEPTED`.

## Granica pojęć LUT

- `SourceHistogramCounts`: niezmienny wynik ręcznego zliczania rzeczywistych pikseli.
- `EditableHistogramDraft`: modyfikowalna kopia, walidacja `int >= 0`, reset i przeliczenie; po edycji wykres i statystyki mogą pokazywać dane robocze z widoczną adnotacją. Nigdy nie podmieniać niejawnie historii źródła.
- `IntensityTransformLUT`: 256-elementowa mapa `uint8` `0..255 -> 0..255`, edycja z walidacją, akcja `Zastosuj` tworzy nowy `ImageDocument`; inny widok i inny ticket niż edycja licznika.

## Dowody przed uznaniem decyzji za IMPLEMENTED

Testy na małych macierzach + GUI smoke Windows + zgodność z PDF + aktualizacja macierzy wymagań. Sam dokument decyzji nie jest dowodem wykonania.


## Checkpoint LAB 2 — wyjątek od reguły etapowania

Użytkownik uznał LAB 1 za funkcjonalnie zakończony i wyraźnie polecił rozpoczęcie LAB 2. Dotychczasowy warunek pełnego Windows GUI QA LAB 1 pozostaje niezakończony; nie jest to automatycznie zatwierdzony tag `v0.1.0`. Dla LAB2 zad.1 utrzymujemy absolutny zakaz OpenCV, a zadania 2–5 zgodnie z PDF dopuszczają OpenCV. **Robocze** zasady: brak wysycenia przez wstępne skalowanie operandów do bezpiecznego zakresu, zwykła różnica ujemna obcinana do 0. Wymagają obserwacji na demo, jeśli prowadząca zdefiniuje je inaczej.
