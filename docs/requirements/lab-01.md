# Laboratorium 1 — wymagania z instrukcji laboratoryjnej

Źródło podstawowe: [LAB1_APOZ2026_2027.pdf](../LAB1_APOZ2026_2027.pdf), strony 1–2.
Zakres poniżej zastępuje wcześniejszą roboczą specyfikację opartą na wykładzie.
Materiał pomocniczy: [wykład 1](../AlgorytmyPO-Z-2026_2027_1z4_W1.pdf).
Instrukcja laboratoryjna ma pierwszeństwo przy różnicach zakresu.

Plan realizacji: [lista małych zadań](../../.agent/plans/lab-01-male-kroki.md).
Specyfikacja i plan opisują wymagania; nie oznaczają, że funkcje już działają.

## Zadanie 1 — środowisko pracy z obrazami (3 pkt)

- Wczytywanie i zapisywanie BMP, TIF, PNG i JPG.
- Duplikowanie obrazu.
- Jednoczesne wyświetlanie wielu obrazów, w tym operandów i wyniku.
- Minimum trzy sposoby wyświetlania: dopasowanie do okna ustalonego przez użytkownika,
  pełny ekran oraz naturalna rozdzielczość (piksel w piksel).

„Zapisz jako”, aktywny dokument i zamykanie dokumentów wynikają także z ogólnych wymagań
repozytorium lub organizacji aplikacji; PDF nie wydziela ich jako osobnych punktów.
„Dashboard” w planie oznacza główne okno desktopowe z menu i obszarem obrazów.

Aktualne ustalenie użytkownika: OpenCV może służyć do otwierania/dekodowania plików;
przeliczenia i algorytmy kursowe pozostają ręczne. Przygotowano `OpenCvImageReader`
w warstwie infrastruktury, z ręcznym kopiowaniem BGR/BGRA do RGB/RGBA. Jest już podłączony do GUI.
Dane dokumentu są tablicami NumPy `uint8` w szarości, RGB lub RGBA; alfa jest zachowana.
Wyższe głębie bitowe wymagają jawnego rozszerzenia, jeśli prowadzący zleci taki wariant.

Workspace utrzymuje kilka dokumentów i aktywny obraz wybrany kliknięciem podokna.
Zapis i duplikacja dotyczą tego kontekstu. Duplikat ma własną tablicę pikseli i początkowo
nie ma ścieżki źródła; zwykły zapis pyta wtedy o nową nazwę. Zapis pod nową nazwą aktualizuje
ścieżkę dopiero po sukcesie. Zamknięcie dokumentu nie usuwa pozostałych obrazów.
Zapis przez Qt obsługuje PNG/BMP/JPEG/TIFF dla szarości i RGB, a RGBA zapisuje w PNG.
TIFF z alfa nie jest obecnie przyjmowany przez czytnik OpenCV, aby nie zmieniać wartości pikseli
przez zachowanie sprawdzonego kodeka. Jest to jawne ograniczenie integracji, nie wymóg kursu.

## Zadanie 2 — tablicowa reprezentacja histogramu / LUT (1,5 pkt)

- Samodzielny algorytm tworzenia tablicy dla obrazów monochromatycznych i kolorowych.
- Tablica zawiera informacje do prezentacji, manipulacji lub analizy histogramu.
- Narzędzie prezentacji **i edycji** tablicy LUT.
- Przesuwanie okienkowe/przewijanie umożliwiające dostęp do całej tablicy.

Wykład, strona 3, określa edycję jako nieobowiązkową, ale PDF laboratorium jej wymaga.
Obowiązuje zakres instrukcji laboratoryjnej.

W tym zadaniu „LUT” oznacza tablicę liczników histogramu. Nie utożsamiać jej automatycznie
z tablicą przekodowania jasności stosowaną w zadaniach 4–5. PDF nie definiuje, czy edycja ma
zmieniać tylko dane analizy, tablicę przekodowania, czy również obraz. Ten efekt wymaga ustalenia
przed implementacją zatwierdzania edycji; samo przeliczenie liczników nie odtwarza obrazu.

Zrealizowano prezentację: Obraz → Wyświetl tablicę LUT… dla aktywnego dokumentu.
Ręczne pętle zliczają piksele do 256 liczników szarości lub trzech kolumn R/G/B, w typie
int64 chroniącym przed przepełnieniem uint8. Dialog prezentuje całą tablicę z przewijaniem,
nazwą obrazu i liczbą pikseli, bez zmiany źródła. RGBA: zliczane są wartości RGB wszystkich
pikseli, alfa pomijana (jawne założenie techniczne). Edycja pozostaje krokiem B07–B09.

## Zadanie 3 — wykres histogramu i statystyki (2,5 pkt)

- Wykres słupkowy na podstawie tablicy histogramu.
- Samodzielne, algorytmiczne normowanie wysokości słupków.
- Opis statystycznych wielkości charakteryzujących obraz.
- Zakaz procedur automatycznie generujących wykres słupkowy.

PDF nie wylicza statystyk. Wykład, strona 4, wskazuje liczbę pikseli, średnią, medianę
i odchylenie standardowe oraz informacje o poziomach jasności. Plan przyjmuje te cztery
statystyki na podstawie wykładu. Dopuszczalne są prymitywy rysowania Qt, np. linie/prostokąty,
z wysokościami obliczonymi samodzielnie.

## Zadanie 4 — manipulacje histogramem (2 pkt)

- Liniowe rozciąganie histogramu i generowanie obrazu po transformacji.
- Selektywne wyrównanie histogramu przez equalizację i generowanie obrazu wynikowego.
- Samodzielna implementacja, bez procedur OpenCV wykonujących te algorytmy.

Wykład, strony 6–8, podaje algorytmy pomocnicze, m.in. equalizację z dystrybuantą i pierwszą
niezerową wartością dystrybuanty. Wybór wzoru, zaokrąglanie i obsługę obrazu stałego należy zapisać
przed implementacją. Wykład pokazuje różne warianty i wyniki — nie traktować ich jako zamiennych.

PDF nie żąda gamma, rozciągania logarytmicznego ani osobnego wariantu z przesyceniem 5%.
Pozostają rozszerzeniami z wykładu, do dodania dopiero po osobnym zleceniu.

## Zadanie 5 — operacje punktowe na obrazach monochromatycznych (2 pkt)

- Negacja.
- Redukcja poziomów szarości przez powtórną kwantyzację; liczba poziomów zadana przez użytkownika.
- Progowanie binarne; próg zadany przez użytkownika przy widocznym histogramie.
- Progowanie **odwrotne z zachowaniem poziomów szarości**; próg zadany przez użytkownika
  przy widocznym histogramie.
- Samodzielne implementacje, bez procedur OpenCV wykonujących te operacje.

Ostatnia operacja nie jest w PDF-ie zdefiniowana wzorem. Wykład na stronach 10–11 opisuje kilka
odmian, w tym progowanie odwrotne binarne i warianty zachowujące szarości/negację z dwoma progami.
Nie rozstrzyga to jednoznacznie wymaganej tu operacji z jednym progiem. Przed implementacją
potrzebny jest wzór lub przykład od prowadzącego, również dla piksela równego progowi.

## Własne obrazy testowe — strona 2

Przygotować własne monochromatyczne obrazy i przetestować funkcjonalności na trzech grupach:

1. Histogram dwumodalny z głęboką doliną: rozdzielone zakresy jasności obiektu i tła.
2. Zawężony zakres tonów: brak skrajnie ciemnych i skrajnie jasnych wartości.
3. Pełny zakres tonów.

Dołączyć opis wejść i obserwowanych wyników. Drobne macierze w pytest sprawdzają poprawność
algorytmów; nie zastępują własnych obrazów do prezentacji.

## Wspólne kryteria implementacyjne

- Zasady repozytorium: [algorithm-policy.md](algorithm-policy.md), `AGENTS.md` i architektura.
- Algorytmy ręczne: jawne liczniki, pętle, LUT przekodowania i kroki obliczeń.
- `cv2.calcHist`, `np.histogram`, `np.bincount`, `cv2.equalizeHist` i analogiczne skróty
  nie stanowią implementacji zadania.
- Obliczenia poza UI; Qt odpowiada za prezentację i zbieranie parametrów.
- Każdy algorytm ma małe testy: normalny przypadek, granice, dtype/zakres,
  niepoprawne wejście i brak zmiany źródła.
- Operacja domyślnie tworzy nowy dokument; źródło pozostaje do porównania.
- PDF nie ustala głębokości bitowej, obsługi alfa ani wariantu transformacji koloru.
  Plan startuje od `uint8`, szarości i RGB jako jawnego założenia technicznego.

## Punktacja

| Zadanie | Punkty |
| --- | ---: |
| 1. Środowisko pracy | 3 |
| 2. Tablica LUT | 1,5 |
| 3. Histogram i statystyki | 2,5 |
| 4. Manipulacje histogramem | 2 |
| 5. Operacje punktowe | 2 |
| **Razem** | **11** |
