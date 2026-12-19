> **HISTORYCZNE / SUPERSEDED** — nie stosować tego planu jako aktualnego źródła wymagań. Obowiązuje `docs/requirements/traceability.md`, `docs/engineering/working-agreement.md`, właściwy PDF i `backlog/backlog.csv`.

# Lab 1 — bardzo małe kroki do realizacji na zajęciach

## Goal

Zrealizować zakres `docs/LAB1_APOZ2026_2027.pdf` (11 pkt) stopniowo, tak aby po każdej zmianie
dało się wskazać konkretny efekt i wyjaśnić go na zajęciach. Ten dokument jest planem przyszłej
implementacji. Analiza i A01–A02 są ukończone. Kolejne zlecenie obejmuje wybór, odczyt
i wyświetlenie obrazu bez cv2; szczegóły w [planie tego wycinka](open-image-without-cv2.md).

„Dashboard” oznacza główne okno aplikacji PySide6 z menu i obszarem obrazów.

## Course requirements

- `docs/LAB1_APOZ2026_2027.pdf`, s. 1: zadania 1–4 i początek zadania 5.
- Ten sam PDF, s. 2: pozostałe operacje punktowe i własne obrazy testowe.
- `docs/requirements/lab-01.md`: uporządkowany zakres i niejednoznaczności.
- `docs/requirements/course.md`: menu, wiele dokumentów, zapis pod nową nazwą.
- `docs/requirements/algorithm-policy.md`: samodzielne implementacje.
- Pomocniczo `../../docs/lectures/AlgorytmyPO-Z-2026_2027_1z4_W1.pdf`, s. 4–8 i 10–11:
  statystyki, histogram, wzory transformacji i przykłady operacji punktowych.

| Część PDF-a | Punkty | Kroki |
| --- | ---: | --- |
| Zadanie 1: pliki, obrazy, widoki | 3 | A01–A26 |
| Zadanie 2: LUT | 1,5 | B01–B09 |
| Zadanie 3: histogram i statystyki | 2,5 | C01–C10 |
| Zadanie 4: transformacje histogramu | 2 | D01–D10 |
| Zadanie 5: operacje punktowe | 2 | E01–E12 |
| Własne obrazy i prezentacja, s. 2 | W ramach powyższych | F01–F06 |

## Constraints

- **Jeden krok na jedno zlecenie. Nie realizować kolejnych numerów automatycznie.**
- Celować w 10–25 minut skupionej implementacji, bez czasu instalacji i pełnych kontroli.
  To orientacyjna wielkość. Jeśli krok okaże się większy, rozbić go na podkroki, np. A09a/A09b.
- Po kroku: demonstracja efektu, krótki opis zmiany i weryfikacji, aktualizacja statusu.
- Algorytm i jego małe testy to jeden krok. Nie odkładać testów algorytmu na koniec labu.
- Algorytmy ręczne, oddzielone od Qt; nie dodawać zależności bez potrzeby.
- Wyniki operacji tworzą nowe dokumenty, bez modyfikacji źródła.
- Początkowe założenie: `uint8`, obrazy 2D w szarości i RGB. Przy A08 jawnie ustalić zachowanie
  dla innych typów, alfa i głębi bitowej; PDF nie określa tych szczegółów.
- Poza zakresem: gamma, logarytm, wariant przesycenia 5%, lab 2, instalator i ozdobniki dashboardu.
- Punkty dotyczą całych zadań PDF-a, nie poszczególnych mikrotasków.

## Current state

Stan wyjściowy sprawdzony podczas analizy 03.10.2026 (przed A01–A02):

- `app/src/apo/__main__.py` wyświetla komunikat o szkielecie; brak startu PySide6.
- `bootstrap.py`, dokument, workspace, histogram i port I/O są pustymi szablonami.
- Katalogi warstw istnieją. Jedyny test sprawdza obecny komunikat entrypointu.
- Brak okna, otwierania/zapisu obrazów i algorytmów; żadnego kroku funkcjonalnego nie ukończono.
- `AGENTS.md` wymaga Pythona 3.12, ale `pyproject.toml` i README wskazują 3.14.
  Rozstrzygnąć w A01; nie zmieniono konfiguracji podczas samej analizy.
- PDF-y dodane wcześniej do indeksu Git pozostają bez zmian.

## Design

Propozycja: główne okno i podokna obrazów, np. `QMdiArea`, rozkładane obok siebie.
To pozwala jednocześnie pokazać źródło i wynik. `QMdiArea` jest wyborem technicznym, nie wymogiem PDF-a.

| Warstwa / pliki | Odpowiedzialność |
| --- | --- |
| `apo.__main__`, `apo.bootstrap` | Uruchomienie Qt i połączenie zależności |
| `apo.ui` — małe moduły okna, obrazu, LUT, histogramu i parametrów | Menu, renderowanie, obsługa wejścia |
| `apo.application`, `ports/image_io.py` | Otwórz, zapisz, duplikuj, uruchom operację, dodaj wynik |
| `apo.domain/image_document.py`, `image_metadata.py`, `workspace.py` | Dokumenty i aktywny dokument |
| `apo.infrastructure/image_io` | Dekodowanie/kodowanie plików, jawna kolejność kanałów |
| `apo.algorithms/histogram.py`, moduły statystyk i transformacji, `point/` | Obliczenia na `ndarray`, bez Qt i plików |
| `app/tests` | Testy matematyczne oraz granic I/O i orkiestracji |

UI wywołuje application; application korzysta z domain i algorithms. Infrastructure realizuje
granicę I/O. Dodawać moduły dopiero przy kroku, który ich potrzebuje.

Tablica liczników histogramu i tablica przekodowania jasności muszą mieć różne nazwy i role.
Zmiana liczby pikseli w tabeli histogramu nie mówi sama w sobie, które piksele obrazu zmienić.

## Implementation steps

Każdy wiersz jest oddzielnym taskiem. Zmienić `[ ]` na `[x]` dopiero po wykonaniu i weryfikacji.
Zlecenie może brzmieć: „Zrób tylko A02 z tego planu”. W grupie domyślnie iść od góry;
poniższe zależności określają minimum dla zmiany kolejności.

### A — uruchomienie i obrazy: zadanie 1, 3 pkt

| Status | ID | Mały task | Efekt / sprawdzenie |
| --- | --- | --- | --- |
| [x] | A01 | Uzgodnić wersję Pythona i sprawdzić środowisko. | Python 3.14 z `.python-version`; konfiguracja i instrukcje spójne, biblioteki importują się, kontrole przechodzą. |
| [x] | A02 | Uruchomić puste główne okno („dashboard”). | `uv run apo` uruchamia puste okno; test w osobnym procesie potwierdza pokazanie i zakończenie po zamknięciu. |
| [x] | A03 | Dodać menu „Plik” i działające „Zakończ”. | Kliknięcie zamyka program. |
| [x] | A04 | Dodać „Otwórz” i dialog wyboru obrazu. | Filtry BMP/TIF/PNG/JPG; anulowanie działa; jeszcze bez odczytu. |
| [x] | A05 | Zdefiniować dokument obrazu i metadane. | Przechowuje tablicę, nazwę i ścieżkę, bez zależności od Qt. |
| [x] | A06 | Zdefiniować workspace z dodawaniem i wyborem dokumentu. | Dwa dokumenty mogą istnieć równocześnie; jeden jest aktywny. |
| [x] | A07 | Napisać odczyt jednego formatu: PNG. | Tablica ma znane wymiary i piksele; test odczytu próbki. |
| [x] | A08 | Ustalić reprezentację szarości/RGB na granicy I/O. | Czerwony i niebieski nie zamieniają kanałów; opisane dtype i reakcja na nieobsługiwane dane. |
| [x] | A09 | Wyświetlić jeden dokument jako obraz. | Po wybraniu PNG widać obraz; odczyt przez application, prezentacja w UI. |
| [x] | A10 | Obsłużyć nieudany odczyt. | Uszkodzony/nieobsługiwany plik daje komunikat; aplikacja dalej działa. |
| [x] | A11 | Dodać odczyt BMP. | BMP otwiera się; test odczytu próbki. |
| [x] | A12 | Dodać odczyt TIF/TIFF. | TIFF otwiera się; jawny komunikat dla nieobsługiwanej odmiany. |
| [x] | A13 | Dodać odczyt JPG/JPEG. | JPEG otwiera się; sprawdzone wymiary i przybliżone kolory z uwzględnieniem stratności. |
| [x] | A14 | Otworzyć drugi obraz w osobnym podoknie. | Otwarcie B nie zastępuje A. |
| [x] | A15 | Powiązać wybór podokna z aktywnym dokumentem. | Kliknięcie A/B zmienia dokument do zapisu/operacji. |
| [x] | A16 | Rozmieścić podokna obok siebie. | Dwa obrazy są widoczne jednocześnie. |
| [x] | A17 | Zamykać pojedynczy dokument. | Zamknięcie A pozostawia B; zamknięcie ostatniego nie zostawia błędnej aktywności. |
| [x] | A18 | Duplikować aktywny obraz. | Drugi dokument ma identyczne piksele i niezależną pamięć; test wyklucza wspólny bufor. |
| [x] | A19 | Dodać „Zapisz jako” dla PNG. | Zapis pod wybraną nazwą daje się ponownie otworzyć; anulowanie działa. |
| [x] | A20 | Dodać zwykłe „Zapisz”. | Zapis do istniejącej ścieżki; duplikat bez ścieżki przechodzi przez wybór nazwy. |
| [x] | A21 | Dodać zapis BMP. | Ponowny odczyt zachowuje piksele obsługiwanego obrazu. |
| [x] | A22 | Dodać zapis TIF/TIFF. | Ponowny odczyt zachowuje piksele obsługiwanego obrazu. |
| [x] | A23 | Dodać zapis JPG/JPEG i obsługę błędu zapisu. | JPEG daje się otworzyć; błąd zapisu daje komunikat i nie zmienia ścieżki dokumentu. |
| [ ] | A24 | Dodać „100% / piksel w piksel”. | Jeden piksel obrazu odpowiada jednemu pikselowi widoku przy zdefiniowanej obsłudze DPI; duży obraz można przewijać. |
| [ ] | A25 | Dodać „Dopasuj do okna”. | Obraz mieści się po zmianie rozmiaru okna, z zachowaniem proporcji. |
| [ ] | A26 | Dodać pełny ekran obrazu i wyjście przez Esc. | Aktywny obraz wypełnia widok pełnoekranowy; po wyjściu wraca poprzedni układ. |

A02–A04 można pokazać na pierwszej sesji. Pierwsze otwarcie i wyświetlenie obrazu wymaga
dojścia do A09. Duplikacja A18 wymaga workspace i wielu dokumentów A14–A15.

### B — tablica LUT: zadanie 2, 1,5 pkt

Wymaga otwierania obrazów i aktywnego dokumentu (A09, A15).

| Status | ID | Mały task | Efekt / sprawdzenie |
| --- | --- | --- | --- |
| [x] | B01 | Policzyć ręcznie histogram szarości. | 256 liczników w pętlach; `[[0, 0], [128, 255]]` daje 2, 1, 1 dla tych poziomów. |
| [x] | B02 | Rozszerzyć liczenie na trzy kanały koloru. | Osobne liczniki R/G/B; suma każdego kanału równa liczbie pikseli; mały test koloru. |
| [x] | B03 | Dodać „Pokaż LUT” dla aktywnego obrazu. | Otwiera się okno tabeli przypisane do dokumentu. |
| [x] | B04 | Wypełnić tabelę poziomami i licznikami szarości. | Pary „poziom–liczba pikseli” zgodne z B01. |
| [x] | B05 | Pokazać dane R/G/B dla koloru. | Kolumny lub wybór kanału pokazują wartości z B02. |
| [x] | B06 | Dodać przewijanie całej LUT. | W małym oknie dostępne poziomy 0 i 255 z poprawnymi etykietami. |
| [ ] | B07 | Ustalić znaczenie edycji LUT z prowadzącym. | Zapisany przykład „zmiana komórki → efekt”; rozróżnione liczniki i przekodowanie. |
| [ ] | B08 | Dodać edycję komórki i walidację. | Wartość poprawna przyjęta, błędna odrzucona; zakres i semantyka według B07. |
| [ ] | B09 | Podłączyć zatwierdzenie edycji. | Uzgodniona zmiana danych/widoku lub nowy obraz jest widoczna; źródło chronione. |

B07 blokuje tylko B08–B09. Prezentację tabeli i grupę C można realizować wcześniej.

### C — histogram i statystyki: zadanie 3, 2,5 pkt

Wymaga B01–B02. Rysowanie można najpierw opracować na znanej testowej tabeli.

| Status | ID | Mały task | Efekt / sprawdzenie |
| --- | --- | --- | --- |
| [ ] | C01 | Obliczyć ręcznie wysokości słupków. | Najwyższy mieści się w wykresie; zera nie powodują dzielenia przez zero; mały test. |
| [ ] | C02 | Narysować słupki znanej tabeli prymitywami Qt. | Wysokości pochodzą z C01; bez generatora wykresów słupkowych. |
| [ ] | C03 | Dodać osie, etykiety i zmianę rozmiaru. | Poziomy 0–255 i skala liczników są czytelne; przeskalowanie zachowuje poprawne wysokości. |
| [ ] | C04 | Podłączyć „Pokaż histogram” do obrazu. | Znany obraz daje zgodny wykres; nazwa dokumentu widoczna. |
| [ ] | C05 | Dodać wybór kanału R/G/B. | Wykres właściwych liczników i opis kanału zmieniają się razem. |
| [ ] | C06 | Obliczyć liczbę pikseli i średnią z liczników. | Zliczanie i suma ważona sprawdzone na małych danych. |
| [ ] | C07 | Obliczyć medianę z histogramu. | Testy parzystej i nieparzystej liczby pikseli ustalają zachowanie środka. |
| [ ] | C08 | Obliczyć odchylenie standardowe z histogramu. | Udokumentowany wariant populacyjny; obraz stały daje 0; mały test innych wartości. |
| [ ] | C09 | Wyświetlić cztery statystyki przy wykresie. | Liczba pikseli, średnia, mediana i odchylenie dotyczą widocznego obrazu/kanału. |
| [ ] | C10 | Powiązać analizę z dokumentem i aktualizacją danych. | Brak danych innego dokumentu; zamknięcie i zatwierdzona edycja mają obsłużony efekt. |

### D — manipulacje histogramem: zadanie 4, 2 pkt

Wymaga B01 i tworzenia dokumentu wynikowego (mechanizm A18). Najpierw szarości.
PDF nie doprecyzowuje transformowania koloru w zadaniu 4; nie wybierać samowolnie modelu koloru.

| Status | ID | Mały task | Efekt / sprawdzenie |
| --- | --- | --- | --- |
| [ ] | D01 | Ustalić wzory i przypadki szczególne. | Zapisane min/max, wariant equalizacji, zaokrąglanie i obraz stały; rozbieżności przykładów jawne. |
| [ ] | D02 | Znaleźć pierwszy i ostatni niezerowy poziom histogramu. | Małe testy sprawdzają min/max, także dla stałego obrazu. |
| [ ] | D03 | Zbudować ręcznie LUT liniowego rozciągania. | Np. 50–150 przechodzi w 0–255 zgodnie z D01; obsłużone min=max. |
| [ ] | D04 | Zastosować LUT do obrazu w pętlach. | Nowa tablica ma oczekiwane piksele; źródło bez zmian; walidacja długości i zakresu LUT. |
| [ ] | D05 | Podłączyć „Rozciągnij liniowo”. | Nowy dokument, źródło pozostaje otwarte; można pokazać histogram wyniku. |
| [ ] | D06 | Porównać rozciąganie na obrazie o wąskim zakresie. | Źródło i wynik obok siebie; histogram pokazuje zmianę. |
| [ ] | D07 | Obliczyć ręcznie histogram skumulowany/dystrybuantę. | Test `[3, 7, 0, 10, 5, 6, 0, 5]` daje `[3, 10, 10, 20, 25, 31, 31, 36]`. |
| [ ] | D08 | Zbudować ręcznie LUT equalizacji według D01. | Test całego mapowania, pierwszej niezerowej dystrybuanty i stałego obrazu. |
| [ ] | D09 | Podłączyć „Wyrównaj histogram”. | LUT stosowana przez D04; osobny dokument wynikowy. |
| [ ] | D10 | Porównać equalizację na własnym obrazie. | Źródło, wynik i oba histogramy; krótki opis zmiany szczegółów. |

D01 wybiera wzory z materiałów, nie nowy algorytm. Wariant wskazany przez prowadzącego zapisać
przed D03/D08. Nie dopisywać gamma ani innych rozszerzeń.

### E — operacje punktowe: zadanie 5, 2 pkt

Wymaga szarości, histogramu C04 i tworzenia dokumentu wynikowego D05.

| Status | ID | Mały task | Efekt / sprawdzenie |
| --- | --- | --- | --- |
| [ ] | E01 | Napisać ręczną negację. | Dla `uint8`: 0→255, 255→0, 100→155; małe testy, źródło bez zmian. |
| [ ] | E02 | Podłączyć „Negacja”. | Negatyw w osobnym dokumencie; komunikat dla koloru zamiast niejawnej konwersji. |
| [ ] | E03 | Zapisać regułę ponownej kwantyzacji. | Podział zakresu, poziomy wyjściowe i zaokrąglenie określone dla np. 2, 3 i 4 poziomów. |
| [ ] | E04 | Napisać ręczną redukcję poziomów. | Nie więcej niż zadana liczba poziomów; testy granic i błędnych parametrów. |
| [ ] | E05 | Dodać wybór liczby poziomów w GUI. | Parametr trafia do E04 i powstaje wynik; anulowanie nie uruchamia operacji. |
| [ ] | E06 | Napisać ręczne progowanie binarne. | Reguła dla `p == T` zapisana; testy poniżej/równo/powyżej progu oraz T=0 i T=255. |
| [ ] | E07 | Dodać wprowadzanie progu przy widocznym histogramie. | Pole/suwak podaje próg; histogram źródła pozostaje widoczny. |
| [ ] | E08 | Podłączyć zastosowanie progu binarnego. | Nowy obraz tylko z wartościami 0/255; źródło zachowane. |
| [ ] | E09 | Ustalić wzór progowania odwrotnego z zachowaniem szarości. | Wzór lub przykład od prowadzącego określa wynik dla `p < T`, `p == T`, `p > T`. |
| [ ] | E10 | Napisać algorytm ustalony w E09. | Testy gałęzi, szarości, progów skrajnych i niezmienności źródła. |
| [ ] | E11 | Podłączyć operację do GUI z histogramem. | Ten sam sposób zadawania progu daje oddzielny dokument wynikowy. |
| [ ] | E12 | Porównać oba progowania na obrazie dwumodalnym. | Przy progu w dolinie można wyjaśnić efekt na obiekcie i tle. |

E09 blokuje tylko E10–E12. Nie zastępować wymaganej operacji zwykłym odwrotnym progowaniem
binarnym na podstawie samej nazwy.

### F — własne obrazy i pokaz: strona 2 PDF-a

F01–F03 można wykonać wcześniej i używać tych obrazów w kolejnych krokach.
Deterministyczne własne obrazy są łatwe do wyjaśnienia; generowanie AI nie jest potrzebne.

| Status | ID | Mały task | Efekt / sprawdzenie |
| --- | --- | --- | --- |
| [ ] | F01 | Przygotować własny obraz z histogramem dwumodalnym. | Obiekt/tło mają rozłączne zakresy i głęboką dolinę; plik w szarości i opis konstrukcji. |
| [ ] | F02 | Przygotować własny obraz o zawężonym zakresie. | Np. tylko 80–150; plik i potwierdzenie zakresu. |
| [ ] | F03 | Przygotować własny obraz z pełnym zakresem tonów. | Gradient/kompozycja zawiera wartości 0–255; plik i opis. |
| [ ] | F04 | Porównać transformacje na trzech własnych obrazach. | Tabela „obraz–operacja–parametr–obserwacja”; operacje z zadań 4–5 pokazane na każdej grupie; w razie potrzeby rozbić na F04a–F04c. |
| [ ] | F05 | Przejść checklistę pięciu zadań PDF-a. | Cztery formaty odczytu/zapisu, trzy widoki, jednoczesne obrazy, edycja/przewijanie LUT, wykres/statystyki i wszystkie operacje sprawdzone. |
| [ ] | F06 | Przygotować scenariusz pokazu i uruchomić kontrole. | Można kolejno pokazać funkcje, parametry i własne obrazy; wyniki kontroli zapisane. |

## Tests and verification

Każdy algorytm wymaga testów: normalny przypadek, 0/max, dtype/zakres, sensowne błędy wejścia,
brak modyfikacji źródła. Sprawdzać pełny mały wynik, nie wyłącznie kształt tablicy.
Przykład wykładu dodać jako regresję po potwierdzeniu wybranego wzoru i zaokrąglania.

I/O: znane kolory i szarości; formaty bezstratne — zgodne piksele, JPEG — uwzględniona stratność.
Duplikacja: niezależna pamięć. GUI: krótki pokaz efektu z ostatniej kolumny, bez testów samego
istnienia każdej pozycji menu.

Przed zakończeniem zadania implementacyjnego wykonać kontrole z `AGENTS.md`:

```powershell
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run pyright
```

Do testów Qt bez ekranu można ustawić `QT_QPA_PLATFORM=offscreen`.
To nie zastępuje ręcznej kontroli pełnego ekranu, wyglądu i pracy z podoknami.

## Progress

- [x] Przeczytano dwie strony PDF-a labu 1.
- [x] Porównano instrukcję ze specyfikacją i odpowiednimi stronami wykładu.
- [x] Sprawdzono aktualny szkielet repozytorium.
- [x] Zaktualizowano specyfikację według PDF-a.
- [x] Rozpisano 73 małe kroki z efektami i zależnościami.
- [x] Rozstrzygnięto wersję Pythona (A01): 3.14, zgodnie z decyzją użytkownika.
- [x] Uruchomiono puste główne okno (A02).
- [x] Dodano menu, wybór i odczyt zdjęcia oraz jego widok bez cv2 (A03–A05, A07–A13).
- [x] Dodano workspace, wiele podokien, aktywny kontekst, zapis i duplikowanie (A06, A14–A23).
- [x] Dodano ręczne zliczanie oraz przewijaną prezentację LUT aktywnego obrazu (B01–B06).
- [ ] Zrealizowano zadanie 1 (A02–A26).
- [ ] Zrealizowano zadanie 2 (B01–B09).
- [ ] Zrealizowano zadanie 3 (C01–C10).
- [ ] Zrealizowano zadanie 4 (D01–D10).
- [ ] Zrealizowano zadanie 5 (E01–E12).
- [ ] Przygotowano obrazy i pokaz (F01–F06).

## Decisions / deviations

- PDF laboratorium ma pierwszeństwo: edycja LUT wymagana, pełny ekran osobnym trybem,
  gamma/logarytm poza planem.
- Statystyki przyjęto na podstawie strony 4 wykładu; PDF wymaga ich ogólnie.
- Edycja LUT i progowanie odwrotne wymagają doprecyzowania tylko zależnych kroków.
- Nie zmieniono kodu, konfiguracji Pythona ani zależności podczas analizy.
- Plan celowo rozbija pięć zadań na pojedyncze zlecenia. Nie narzuca liczby spotkań.

Kolejna decyzja użytkownika: OpenCV dopuszczone do odczytu plików, przy zachowaniu ręcznych
przeliczeń. Przygotowano `OpenCvImageReader` zgodny z portem `ImageReader`; do GUI zostanie
podłączony w osobnym kroku. Dekodowanie przez `cv2.imdecode`, kanały kopiowane w pętlach,
bez `cv2.cvtColor` i bez implementacji bibliotecznych algorytmów kursowych.
Wspólne testy kontraktu odczytu obejmują obecnie oba czytniki. Szczegóły ograniczeń w README.
Rozpoznawanie obrazów zapisanych jako RGB z równymi kanałami i kopiowanie ich do szarości
są również ręczne. Weryfikacja przygotowanego czytnika: 37 testów przeszło, ruff check,
ruff format --check i pyright bez błędów; poprawnie odczytano wszystkie 7 zdjęć z `resources/`.
`bootstrap.py` nadal używa `QtImageReader` — podłączenie OpenCV pozostaje następnym krokiem.

Realizacja A01–A02:

- Użytkownik wybrał Python 3.14 zgodnie z `.python-version`, zastępując wcześniejszy wymóg 3.12.
  Ujednolicone wymagania projektu, ruff, pyright, README, `AGENTS.md`, wymagania ogólne i ADR-0001.
  Bootstrap odczytuje wersję z `.python-version` i nie zgłasza sukcesu po błędzie narzędzi.
- `apo.bootstrap` tworzy aplikację Qt i uruchamia pętlę zdarzeń; `apo.ui.main_window` zawiera
  puste okno. Oba entrypointy przekazują kod zakończenia.
- Istniejący test komunikatu zastąpiono kontrolą uruchomienia i zamknięcia okna w osobnym procesie.
- Potwierdzono Python 3.14 i importy NumPy, OpenCV oraz PySide6. Test okna izoluje Qt
  w osobnym procesie i używa `offscreen`; kontroluje pokazanie jednego okna, jego zamknięcie
  oraz kod zakończenia 0. Nie wykonywano ręcznej oceny wyglądu na pulpicie.

## Result

Ukończono B01–B06: akcja Obraz → Wyświetl tablicę LUT… prezentuje 256 poziomów
i liczniki szarości/RGB dla aktywnego obrazu. Algorytm działa ręcznie na pikselach, bez zmiany
źródła. Weryfikacja: 90 testów, ruff i pyright bez błędów. Edycja B07–B09 pozostaje do ustalenia
i implementacji. Szczegóły: [plan prezentacji LUT](image-lut.md).

Dostarczono analizę, plan 73 kroków i specyfikację zgodną z PDF-em. Ukończono A01 i A02:
spójne środowisko Python 3.14 oraz puste główne okno PySide6 uruchamiane przez `uv run apo`.
Ukończono również A03–A05 i A07–A13: menu, dialog, dokument, odczyt i prezentację zdjęcia bez cv2.
Ukończono A06 i A14–A23: workspace, wiele obrazów, wybór aktywnego dokumentu, zapis
oraz duplikację. GUI używa już przygotowanego czytnika OpenCV. Pełny opis aktualnego wycinka:
[workspace, zapis i duplikowanie](workspace-save-duplicate.md). Pozostają A24–A26 i dalsze grupy
planu. Do końcowego pokazu potrzebne są wszystkie zadania i własne obrazy.

Ukończony wycinek otwierania zdjęcia jest opisany w `open-image-without-cv2.md`.
Obejmuje menu, dialog, dokument, odczyt PNG/BMP/JPEG/TIFF i widok jednego obrazu z przewijaniem.
Nie obejmuje workspace A06, równoczesnych podokien, zapisu ani duplikacji. Odczyt przez Qt,
bez importów cv2; zaakceptowane RGB/RGBA i szarości `uint8`.

Weryfikacja otwierania zdjęcia: 18 testów przeszło; ruff check, ruff format --check i pyright
bez błędów. Testy obejmują kolor, szarości, alfa, padding, formaty, błędy oraz menu i anulowanie.

Weryfikacja A01–A02 03.10.2026: `uv run pytest` — 1 test przeszedł;
`uv run ruff check .` i `uv run ruff format --check .` — bez błędów;
`uv run pyright` — 0 błędów i ostrzeżeń. `app/main.py` uruchamia teraz tę samą aplikację,
więc wcześniejszy problem formatowania tego pliku również został usunięty.

Weryfikacja analizy 03.10.2026:

- Sprawdzono 73 unikalne identyfikatory zadań; wszystkie linki lokalne w zmienionej dokumentacji działają.
- `uv run pytest`: 1 test przeszedł (test istniejącego szkieletu, nie przyszłych funkcji).
- `uv run pyright`: 0 błędów i ostrzeżeń.
- `uv run ruff check .`: istniejący błąd E703 w `app/main.py:1` (zbędny średnik).
- `uv run ruff format --check .`: istniejące niepoprawne formatowanie `app/main.py`.
- `git diff --check`: brak błędów białych znaków w zmianach śledzonych plików.
- Nie poprawiano `app/main.py`, ponieważ zlecenie dotyczy analizy i podziału pracy.
