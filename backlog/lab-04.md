# LAB4 — plan realizacji

[Plan główny](README.md) · [PDF LAB4, str. 1](../docs/Lab4_APOZ2026_2027.pdf) · [Specyfikacja repozytorium](../docs/requirements/lab-04.md)

LAB4 bierze maskę binarną i zwraca wektor cech wybranego obiektu. Wynik można
obejrzeć w aplikacji oraz zaimportować do Excela. Drugie zadanie dostarcza
jedną zaawansowaną operację obrazową. Kod obu zadań jest do napisania.

## Menu `Lab 4` w oknie obrazu

| Polecenie | Ścieżka użytkownika |
|---|---|
| Cechy obiektu… | Otwórz maskę → wybierz akcję → sprawdź zaznaczenie i pomiary → `Zapisz CSV…`. Przy jednej składowej zaznaczenie jest automatyczne. |
| Detekcja linii (Hough)… | Otwórz mapę krawędzi lub użyj wyniku Canny z LAB2 → wybierz akcję → ustaw próg głosów → `Wykonaj - nowy obraz`. |

Druga pozycja jest propozycją dla `DEC-08`. Po wybraniu inpaintingu w tym
samym miejscu byłaby akcja `Uzupełnij ubytek…`. Każde zadanie prowadzi do
jednego narzędzia. Okno pomiarów zawiera tabelę i eksport, a źródło pozostaje
widoczne obok.

## Z1. Cechy obiektu binarnego — 3 pkt

### L4-001 — maska i wybór obiektu

- **Wejście.** Maska jednokanałowa `uint8` w kodowaniu `0/1` albo
  `0/255`, domyślnie obiekt jasny. Użytkownik może zmienić polaryzację
  dla czarnego znaku na białym tle. Brak obiektu i obecność pośrednich
  odcieni po walidacji oznaczają komunikat w narzędziu.
- **Algorytm.** Etykietować składowe przez przejście BFS po ośmiu sąsiadach.
  Początek w lewym górnym rogu i stała kolejność przejścia dają powtarzalne
  numery. Zwrócić etykiety, liczbę pikseli i prostokąt ograniczający każdej
  składowej. Z UI przekazujemy identyfikator wybranego obiektu oraz polaryzację.
- **Obsługa.** Jedną składową mierzymy od razu. Przy wielu składowych
  użytkownik wskazuje obiekt z krótkiej listy i widzi podświetlenie w oknie
  źródła. Opcja `Cała maska` mierzy wszystkie piksele obiektu razem.
  Jest przeznaczona np. dla dwukropka i wykrzyknika, gdy na masce jest
  jeden znak złożony z kilku części. Próbki do demo zawierają po jednym
  takim znaku na plik i osobny plik do testowania wyboru składowej.
- **Odbiór.** Dwa oddzielne obiekty, dwukropek, piksele po przekątnej,
  maska bez obiektu oraz odwrócona polaryzacja. Podświetlenie musi
  odpowiadać pikselom faktycznie uwzględnionym w tabeli.
  [W3, str. 9–10](../docs/lectures/AlgorytmyPO-Z-2026_2027_3z4_W3seg_anal_grabcut_impating.pdf#page=9) · [W4, str. 4](../docs/lectures/AlgorytmyPO-Z-2026_2027_4z4rozp%20AI.pdf#page=4)

### L4-002 — momenty geometryczne

- **Propozycja do `DEC-07`.** Ręczne momenty zwykłe i centralne do rzędu 3,
  oraz znormalizowane centralne dla rzędu 2 i 3. W3 na str. 11–12 podaje
  definicje, normalizację i przykład API liczącego do rzędu 3. PDF wymaga
  momentów, pozostawiając wybór rzędu. Niezmienniki momentowe są w wykładzie
  osobną pochodną momentów i obecny plan kończy się na momentach.
- **Algorytm.** Dla obiektu każdy piksel ma wagę 1. Przy `x` rosnącym
  w prawo i `y` w dół policzyć `m[p,q] = sum(x**p * y**q)`,
  środek `(m10/m00, m01/m00)`, następnie sumy względem środka i ich
  normalizację. Zachować współrzędne obrazu również przy pomiarze składowej.
- **Odbiór.** Dla prostokąta 3×2 z lewym górnym pikselem w `(0,0)` uzyskać
  `m00=6`, `m10=6`, `m01=3`, środek `(1, 0.5)`. Przesunąć figurę
  i sprawdzić, że zmieniają się momenty zwykłe zależne od pozycji, a
  momenty centralne pozostają równe w granicach tolerancji.

### L4-003 — pole powierzchni i obwód

- **Pole** to liczba pikseli obiektu w `px²`, zgodnie z opisem W3 i W4.
- **Obwód** w `px` proponujemy liczyć po odsłoniętych krawędziach
  jednostkowych kwadratów pikseli. Obejmuje krawędzie przy tle, kontury
  otworów i brzegi obrazu. To jawna konwencja dyskretna do `DEC-07`.
  Obwód kształtu skośnego może różnić się od długości konturu euklidesowego
  z przykładu `arcLength` w W3. Konwencję trzeba podać w dokumentacji wyników.
- **Odbiór.** Prostokąt 3×2 ma pole 6 i obwód 10. Pierścień z ramki 3×3
  ma pole 8 i obwód 16. Jeden piksel ma pole 1 i obwód 4. Powtórzyć
  przypadek przy granicy obrazu i sprawdzić otwór.
  [W3, str. 10](../docs/lectures/AlgorytmyPO-Z-2026_2027_3z4_W3seg_anal_grabcut_impating.pdf#page=10)

### L4-004 — współczynniki kształtu i tabela wyników

| Współczynnik | Obliczenie |
|---|---|
| `aspectRatio` | Szerokość podzielona przez wysokość prostokąta ograniczającego równoległego do osi obrazu. |
| `extent` | Pole obiektu podzielone przez pole prostokąta ograniczającego. |
| `solidity` | Pole obiektu podzielone przez pole jego wypukłej otoczki. Wyznaczyć otoczkę z narożników kwadratów pikseli np. algorytmem monotone chain i policzyć pole wzorem Gaussa. W obu polach użyć tej samej geometrii `px²`. |
| `equivalentDiameter` | `sqrt(4*A/pi)`, średnica koła o polu równym polu obiektu, w `px`. |

- W3 na str. 10–11 podaje też inne współczynniki cyrkularności, część
  oznaczoną jako materiał do implementacji. Lista w aktualnym PDF LAB4
  i zestawienie zadania na str. 3 W3 wskazują te same cztery nazwy.
  Większy zakres wymaga osobnego ustalenia z prowadzącą.
- Okno `Cechy obiektu` tworzy tabelę z wynikiem pomiaru dla danego UUID
  i zaznaczenia. Na górze widać źródło i obiekt, w tabeli nazwę pomiaru,
  wartość i jednostkę. Wiersze momentów są w tej samej przewijanej tabeli.
  Zmiana zaznaczenia odświeża tabelę, a eksport dotyczy widocznego pomiaru.
- **Odbiór.** Prostokąt 3×2 daje `aspectRatio=1,5` oraz `extent=solidity=1`.
  Wklęsła figura ma `solidity<1`. Sprawdzić piksel, linię szerokości
  jednego piksela i dokładność równoważnej średnicy.

### L4-005 — eksport tekstowy do Excela

- Akcja `Zapisz CSV…` zapisuje jeden wiersz pomiaru. Nagłówek ma stałą
  kolejność, osobno identyfikuje źródło i wybór obiektu, następnie podaje
  pole, obwód, cztery współczynniki i momenty. Dodać jednostki
  w nazwach kolumn, gdzie mają zastosowanie, np. `pole_px2`,
  `obwod_px` i `equivalentDiameter_px`.
- Użyć standardowego modułu `csv`, UTF-8 z BOM, separatora średnik
  i przecinka dziesiętnego do importu w polskim Excelu. Formatowanie tabeli
  może pokazać mniej cyfr, lecz zapis korzysta z dokładności obliczeń.
- **Odbiór.** Otworzyć plik w Excelu, sprawdzić polską nazwę pliku,
  osobne kolumny i wszystkie wartości liczbowe. Błąd zapisu obsłużyć
  w tym samym oknie i zostawić możliwość ponowienia.

### L4-006 — dane demonstracyjne i porównania

Wykonać własne binarne próbki gwiazdki, wykrzyknika, dwukropka, przecinka
i średnika. Dołożyć prostokąt, obiekt wklęsły, pierścień i obraz z kilkoma
składowymi. W raporcie dla każdego zapisać ustawienia, wybrany obiekt i
spodziewane własności. Zgodnie z W4 sprawdzić przykłady przesunięcia,
obrotu o 90° i skali, porównując zachowanie konkretnych miar. Przykładowo
obrót prostokąta o 90° zamienia szerokość z wysokością i odwraca
`aspectRatio`. [W4, str. 4](../docs/lectures/AlgorytmyPO-Z-2026_2027_4z4rozp%20AI.pdf#page=4)

## Z2. Hough lub inpainting — 2 pkt

### L4-007 — wybór i algorytm

**Rekomendacja dla `DEC-08`.** Wybrać detekcję prostych transformatą
Hougha. Wynik można przetestować na narysowanych liniach o znanym
położeniu i na już dostępnej mapie krawędzi Canny. W4 wymienia
transformatę Hougha także jako temat mini-projektu. Zakres tego ticketu
wynika z instrukcji LAB4 i obejmuje detekcję prostych.

1. Przyjąć mapę krawędzi `0/1` lub `0/255`. Dla każdego piksela krawędzi
   oddać głosy do akumulatora `(rho, theta)` według
   `rho = x*cos(theta) + y*sin(theta)`. Domyślnie krok kąta 1°,
   krok `rho` 1 px, kąt z `[0°, 180°)`, a podpisana odległość
   z zakresu wyliczonego z przekątnej obrazu.
2. Wybrać maksima powyżej albo równe liczbie głosów podanej przez użytkownika.
   Tłumić sąsiadujące piki i uwzględnić równoważne reprezentacje przy
   przejściu przez 0°/180°. Zwrócić parametry, liczbę głosów i odcinki
   przycięte do granic obrazu.
3. Porównać wynik na poziomie linii z pozycjami wzorcowymi, z tolerancją
   wynikającą z rozdzielczości akumulatora. Sprawdzić linie poziome,
   pionowe, skośne i przecinające się, puste wejście i próg, który odrzuca
   wszystkie linie.

### L4-008 — formularz i zapis wyniku

- W małym oknie pokazać źródło i `Minimalna liczba głosów`. Dla obrazu
  w skali szarości podpowiedzieć użycie istniejącego Canny z LAB2.
  Parametry kroku akumulatora mają wartości domyślne opisane w instrukcji.
- Wykonać obliczenia w tle. Linie nałożyć w wyróżniającej się szarości na
  kopię czarno-białej mapy krawędzi i otworzyć jako osobny wynik
  `uint8` o wymiarach źródła. Pozwala to zapisać linie przez standardowy
  zapis obrazu i zachować kontrakt istniejącego `OperationService`.
  Podać liczbę wykrytych linii. Przy zerowym wyniku pokazać komunikat
  i pozwolić zmienić próg w tym samym formularzu.

**Jeżeli wybrany zostanie inpainting**, odpowiednio zmienić zakres
`L4-007` i `L4-008`. Zaplanować własne uzupełnianie zaznaczonej maski
od brzegu do środka z użyciem znanych sąsiadów. W3 na str. 14–15
opisuje metody i biblioteczne przykłady. Jedno narzędzie ma pozwolić
zaznaczyć ubytek, wyczyścić zaznaczenie i utworzyć nowy obraz.
Odbiór na syntetycznej rysie z dostępnym oryginałem i na zdjęciu,
ze sprawdzeniem pikseli poza maską i odrzucenia maski całkowitej.

## L4-009 — odbiór LAB4

Przejść od szarego źródła przez maskę LAB3 do pomiaru i importu w Excelu.
Osobno zapisać demonstrację wybranej funkcji Z2. Sprawdzić wyniki
kontrolne, otwieranie okien z właściwego dokumentu, zapis, ponowne
otwarcie i regresję LAB1–3. Po wykonaniu checków repozytorium i ręcznym
smoke Windows zebrać dowody wydania `v0.4.0`.

**Planowane miejsca zmian.** Obliczenia w `apo.algorithms`, wybór
maski i składanie raportu w `apo.application`, zapis CSV w
`apo.infrastructure`. `ImageWindow` i `WindowManager` udostępniają
narzędzia związane ze źródłem. Dla analizy zwracamy dane pomiaru do
tabeli, a operacja obrazowa Z2 korzysta z istniejącej ścieżki
tworzenia dokumentu wynikowego.
