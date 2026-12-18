# LAB4 — plan realizacji

[Plan główny](README.md) · [PDF LAB4, str. 1](../docs/Lab4_APOZ2026_2027.pdf) · [Specyfikacja repozytorium](../docs/requirements/lab-04.md) · [Plan OpenCV](opencv-refactor.md#4-lab4-od-razu-z-opencv)

LAB4 bierze maskę binarną i zwraca wektor cech wybranego obiektu. Wynik można
obejrzeć w aplikacji oraz zaimportować do Excela. Drugie zadanie dostarcza
jedną zaawansowaną operację obrazową. Użytkownik zamknął zadanie 1
2026-12-19.
[Scenariusz pokazu i maski](../docs/LAB4_ZADANIE_1_POKAZ.md)

## Kolejność prac

1. **`L4-001`** udostępnia wybór obiektu i podświetlenie w oknie źródła.
   Po tym kroku można przejść z maski LAB3 do wyboru składowych w LAB4.
2. **`L4-002`–`L4-004`** dodają momenty, pole, obwód i cztery
   współczynniki w jednej tabeli. `DEC-07` przyjmuje momenty
   do rzędu 3, pole pikselowe i obwód po odsłoniętych bokach pikseli.
3. **`L4-005`–`L4-006`** dodają eksport CSV i próby na figurach oraz
   znakach wskazanych w PDF.
4. **`L4-007`–`L4-008`** dostarczają jedną funkcję z zad. 2.
   W `DEC-08` proponujemy Hougha, ponieważ korzysta z istniejącej
   mapy krawędzi Canny i ma prosty scenariusz odbioru.
5. **`L4-009`** kończy odbiór obu zadań i sprawdza cały przepływ od
   maski LAB3 do pliku otwartego w Excelu.

W3, str. 9–12, daje definicje cech i przykłady OpenCV. W4, str. 4,
łączy etykietowanie obiektów z pomiarem, a str. 7–10 odróżnia kontrolę
liczb od sprawdzenia działania na danych użytkownika.
[W3](../docs/lectures/AlgorytmyPO-Z-2026_2027_3z4_W3seg_anal_grabcut_impating.pdf#page=9) · [W4](../docs/lectures/AlgorytmyPO-Z-2026_2027_4z4rozp%20AI.pdf#page=4)

## Menu `Lab 4` w oknie obrazu

| Polecenie | Ścieżka użytkownika |
|---|---|
| Cechy obiektu… | Otwórz maskę → wybierz akcję → sprawdź zaznaczenie i pomiary → `Zapisz CSV…`. Domyślny wybór pozwala od razu obejrzeć wynik. |
| Detekcja linii (Hough)… | Otwórz mapę krawędzi lub użyj wyniku Canny z LAB2 → wybierz akcję → ustaw próg głosów → `Wykonaj - nowy obraz`. |

Druga pozycja jest propozycją dla `DEC-08`. Po wybraniu inpaintingu w tym
samym miejscu byłaby akcja `Uzupełnij ubytek…`. Każde zadanie prowadzi do
jednego narzędzia. Okno pomiarów zawiera tabelę i eksport, a źródło pozostaje
widoczne obok.

## Z1. Cechy obiektu binarnego — 3 pkt

### L4-001 — maska i wybór obiektu

- **Stan.** `ACCEPTED`. Instrukcja LAB4 wymaga
  pomiaru obiektu binarnego. W4, str. 4, wskazuje etykietowanie, a W3,
  str. 10, zwraca uwagę na ramkę przy wydzielaniu konturów. Etykieta
  tła jest pomijana przy wyborze składowej.
- **Wejście.** Maska jednokanałowa `uint8` w kodowaniu `0/1` albo
  `0/255`, domyślnie obiekt jasny. Użytkownik może zmienić polaryzację
  dla czarnego znaku na białym tle. Brak obiektu i obecność pośrednich
  odcieni po walidacji oznaczają komunikat w narzędziu.
- **Algorytm.** Worker wywołuje `cv2.connectedComponentsWithStats` z
  `connectivity=8` dla maski aktualnej polaryzacji. Etykieta 0 oznacza
  tło. Statystyki dostarczają liczbę pikseli i prostokąt każdej składowej.
  Lista obiektów odwołuje się do etykiet wyznaczonych dla aktualnej maski.
- **Obsługa.** Jedną składową wybieramy od razu. Przy wielu składowych
  wybór początkowy to `Cała maska`, widoczny nad tabelą pomiarów.
  Listę można przełączyć na pojedynczy obiekt. `Cała maska` pozwala
  zmierzyć dwukropek i wykrzyknik jako pojedyncze znaki składające się z
  kilku części. Podświetlenie w oknie źródła obejmuje dokładnie wybrane
  piksele i znika po zamknięciu narzędzia. Wynik i lista są związane
  z `document_id` źródła, także po zmianie aktywnego okna i zoomie.
- **Granica ticketu.** Pierwszy krok dostarcza walidację, polaryzację,
  wybór składowej i podświetlenie. Statystyki etykiet udostępniają
  liczbę pikseli i prostokąt dla następnych ticketów. Wspólna tabela
  i eksport dołączają w `L4-004` i `L4-005`.
- **Odbiór.** Testy obejmują wybór całości lub składowej, piksele po
  przekątnej, maskę bez obiektu oraz odwróconą polaryzację. Test
  natywnych okien Windows sprawdza podświetlenie po zmianie zoomu i
  aktywnego okna, walidację, zamknięcie narzędzia i zamknięcie źródła
  podczas obliczeń.
  [W3, str. 9–10](../docs/lectures/AlgorytmyPO-Z-2026_2027_3z4_W3seg_anal_grabcut_impating.pdf#page=9) · [W4, str. 4](../docs/lectures/AlgorytmyPO-Z-2026_2027_4z4rozp%20AI.pdf#page=4)

### L4-002 — momenty geometryczne

- **Konwencja `DEC-07`.** Momenty zwykłe i centralne do rzędu 3,
  oraz znormalizowane centralne dla rzędu 2 i 3. W3 na str. 11–12 podaje
  definicje, normalizację i przykład API liczącego do rzędu 3. PDF wymaga
  momentów, pozostawiając wybór rzędu. Niezmienniki momentowe są w wykładzie
  osobną pochodną momentów i obecny plan kończy się na momentach.
- **Algorytm.** Wywołać `cv2.moments(mask, binaryImage=True)` dla maski
  zachowującej współrzędne obrazu. Każdy piksel obiektu ma wagę 1 w obu
  kodowaniach maski. Środek to `(m10/m00, m01/m00)` dla `m00 > 0`.
  [Dokumentacja analizy kształtów](https://docs.opencv.org/4.x/d3/dc0/group__imgproc__shape.html)
- **Odbiór.** Dla prostokąta 3×2 z lewym górnym pikselem w `(0,0)` uzyskać
  `m00=6`, `m10=6`, `m01=3`, środek `(1, 0.5)`. Przesunąć figurę
  i sprawdzić, że zmieniają się momenty zwykłe zależne od pozycji, a
  momenty centralne pozostają równe w granicach tolerancji.

### L4-003 — pole powierzchni i obwód

- **Pole** to liczba pikseli obiektu w `px²`, zgodnie z opisem W3 i W4.
  Wynik bierzemy z momentu `m00` wybranej maski. Dla prostokąta 3×2
  wynosi 6 px².
- **Obwód** w `px` liczymy po odsłoniętych krawędziach
  jednostkowych kwadratów pikseli. Od `4 * pole` odjąć po dwa za każdą
  parę pikseli obiektu stykających się bokiem, np. licząc wspólne niezera
  sąsiednich wierszy i kolumn. Wynik obejmuje krawędzie przy tle, kontury
  otworów i brzegi obrazu. Konwencję `DEC-07` opisuje scenariusz pokazu.
- **Odbiór.** Prostokąt 3×2 ma pole 6 i obwód 10. Pierścień z ramki 3×3
  ma pole 8 i obwód 16. Jeden piksel ma pole 1 i obwód 4. Powtórzyć
  przypadek przy granicy obrazu i sprawdzić otwór.
  [W3, str. 10](../docs/lectures/AlgorytmyPO-Z-2026_2027_3z4_W3seg_anal_grabcut_impating.pdf#page=10)

### L4-004 — współczynniki kształtu i tabela wyników

| Współczynnik | Obliczenie |
|---|---|
| `aspectRatio` | Szerokość podzielona przez wysokość prostokąta ograniczającego równoległego do osi obrazu. |
| `extent` | Pole obiektu podzielone przez pole prostokąta ograniczającego. |
| `solidity` | Pole obiektu podzielone przez pole wypukłej otoczki. Użyć `cv2.convexHull` na narożnikach kwadratów pikseli i `cv2.contourArea` dla tej otoczki. Oba pola są w `px²`. |
| `equivalentDiameter` | `sqrt(4*A/pi)`, średnica koła o polu równym polu obiektu, w `px`. |

- W3 na str. 10–11 podaje też inne współczynniki cyrkularności, część
  oznaczoną jako materiał do implementacji. Lista w aktualnym PDF LAB4
  i zestawienie zadania na str. 3 W3 wskazują te same cztery nazwy.
  Większy zakres wymaga osobnego ustalenia z prowadzącą.
- Okno `Cechy obiektu` tworzy tabelę z wynikiem pomiaru dla danego UUID
  i zaznaczenia. Na górze widać źródło i obiekt, w tabeli nazwę pomiaru,
  wartość i jednostkę. Wiersze momentów są w tej samej przewijanej tabeli.
  Zmiana zaznaczenia odświeża tabelę, a eksport dotyczy widocznego pomiaru.
  Dla całej maski pole obejmuje wszystkie piksele obiektu, a otoczka
  obejmuje także przerwy między częściami znaku.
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
- **Odbiór.** Test GUI zapisuje i odczytuje CSV oraz sprawdza jego
  nagłówek i wartości. Błąd zapisu pojawia się w tym samym oknie.
  Import w Excelu jest krokiem scenariusza pokazu.

### L4-006 — dane demonstracyjne i porównania

Próbki gwiazdki, wykrzyknika, dwukropka, przecinka, średnika i
prostokąta są w `resources/lab4/`. Testy jednostkowe obejmują też
figurę wklęsłą, pierścień, pojedynczy piksel, przesunięcie, obrót
i zmianę skali. [Maski i wartości kontrolne](../docs/LAB4_ZADANIE_1_POKAZ.md#wyniki-kontrolne)

## Z2. Hough lub inpainting — 2 pkt

### Porównanie wariantów

[Instrukcja LAB4](../docs/Lab4_APOZ2026_2027.pdf#page=1) wymaga jednej
funkcji. W wariancie Hougha szukamy prostych na mapie krawędzi.
W wariancie inpaintingu rekonstruujemy fragment wskazany maską.

| Obszar | Detekcja prostych Hougha | Inpainting |
|---|---|---|
| Kod obliczeń | Istniejący Canny przygotowuje mapę. `cv2.HoughLines` zwraca parametry prostych, które trzeba narysować na wyniku. | Po przygotowaniu maski `cv2.inpaint` zwraca gotowy obraz. |
| Obsługa | Możemy wywołać Canny w tym samym narzędziu, pokazać jedną kontrolkę minimalnej liczby głosów i otworzyć wynik obok źródła. | Z gotową maską wystarczy wskazać drugi obraz. Bez gotowej maski potrzeba zaznaczania ubytku, podglądu i czyszczenia zaznaczenia. |
| Test i pokaz | Na obrazie z prostymi o znanym położeniu sprawdzamy kąt i położenie z tolerancją. Na zdjęciu pokazujemy np. krawędzie okna. Próg głosów wpływa na liczbę wykryć. | Na obrazie z dodaną rysą porównujemy rekonstrukcję z oryginałem i sprawdzamy zachowanie pikseli poza maską. Na zdjęciu oceniamy też wizualnie wynik. |

Przy priorytecie prostego przepływu w obecnym GUI rekomendacja to
Hough z przygotowaniem krawędzi w tej samej akcji. Inpainting ma
krótszy etap obliczeń, gdy użytkownik dysponuje gotową maską.
Wybrany wariant zapiszemy w `DEC-08`.

### L4-007 — wybór i algorytm

**Rekomendacja dla `DEC-08`.** Wybrać detekcję prostych transformatą
Hougha. Wynik można przetestować na narysowanych liniach o znanym
położeniu i na już dostępnej mapie krawędzi Canny. W4 wymienia
transformatę Hougha także jako temat mini-projektu. Zakres tego ticketu
wynika z instrukcji LAB4 i obejmuje detekcję prostych.

1. Przyjąć mapę krawędzi `uint8` w kodowaniu `0/1` lub `0/255`.
   Wywołać `cv2.HoughLines` na jej kopii z krokiem `rho=1` px,
   krokiem kąta `theta=pi/180` i przedziałem `[0, pi)`.
2. Przekazać próg o jeden mniejszy od minimalnej liczby głosów z formularza,
   aby zachować regułę „co najmniej”. W próbie z ośmioma jasnymi pikselami
   w wierszu wywołanie z progiem 7 zwróciło linię, a z progiem 8 jej
   nie zwróciło. Przeliczyć wykryte pary `(rho, theta)` na odcinki
   przycięte do obrazu. [Dokumentacja HoughLines](https://docs.opencv.org/5.0/js_tutorials/js_imgproc/js_houghlines/js_houghlines.html)
3. Porównać wykryte linie z pozycjami wzorcowymi. Na dłuższych odcinkach
   kontrolnych zapisać tolerancję kąta i odległości zależną od
   rozdzielczości akumulatora. Sprawdzić linie poziome, pionowe, skośne
   i przecinające się, pustą mapę i próg, który odrzuca wszystkie linie.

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
`L4-007` i `L4-008`. Użyć `cv2.inpaint` z maską ubytku 0/255,
dodatnim promieniem i wybraną metodą, np. `INPAINT_TELEA`. W3 na str. 14–15
opisuje metody i biblioteczne przykłady. Jedno narzędzie ma pozwolić
zaznaczyć ubytek, wyczyścić zaznaczenie i utworzyć nowy obraz.
Odbiór na syntetycznej rysie z dostępnym oryginałem i na zdjęciu,
ze sprawdzeniem pikseli poza maską i odrzucenia maski całkowitej.
[Dokumentacja inpaint](https://docs.opencv.org/5.0.0-alpha/d7/d8b/group__photo__inpaint.html)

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
