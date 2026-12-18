# LAB3 — plan realizacji

[Plan główny](README.md) · [PDF LAB3, str. 1](../docs/Lab3_APOZ2026_2027.pdf) · [Specyfikacja repozytorium](../docs/requirements/lab-03.md)

Po LAB3 użytkownik może otworzyć obraz, zastosować cztery metody segmentacji
i użyć otrzymanej maski np. do morfologii, szkieletyzacji lub analizy w LAB4.
Każdy wynik obrazowy można porównać ze źródłem i zapisać osobno.

## Menu `Lab 3` w oknie obrazu

| Polecenie | Pierwszy widok po kliknięciu |
|---|---|
| Rozciąganie histogramu… | Obecne narzędzie z wybranym rozciąganiem i polami zakresu. |
| Progowanie dwoma progami… | Wspólny widok histogramu, dwóch granic i przycisku wykonania. |
| Progowanie Otsu | Od razu oblicza maskę. Próg jest podany przy wyniku. |
| Progowanie adaptacyjne… | Jeden formularz z metodą, rozmiarem okna, wartością C i polaryzacją wyniku. |
| Segmentacja GraphCut… | Dwa tryby oznaczania na obrazie i przycisk wykonania. |
| Morfologia… | Odebrany dialog z wyborem spośród czterech operacji i podglądem elementu 5×5. |
| Szkieletyzacja | Od razu tworzy szkielet z maski binarnej. |

Wpisy Z2 używają tego samego menu obrazu. Regresja LAB1 obejmuje dotychczasowe
progowanie przy histogramie. GraphCut i pozostałe metody Z2
przyjmują obraz jednokanałowy `uint8`, a ich maska ma wartości `0/255`.
Szkieletyzacja akceptuje także maski `0/1`. Jeśli wejście nie jest odpowiednie,
podajemy przyczynę w menu lub w krótkim komunikacie, np. „Najpierw utwórz maskę binarną”.

## Z1. Rozciąganie histogramu — 1 pkt

### L3-001 — potwierdzenie istniejącego zakresu i skrót z menu

- **Stan.** Ręczne `stretch_linear` oraz cztery pola `p1, p2, q3, q4`
  już działają przez `Przekształcenia → Rozciąganie histogramu…`.
  Próba Qt offscreen potwierdziła mapowanie `80–120 → 10–110`, osobny wynik
  i otwarcie obu histogramów. Otwarty pozostaje odbiór Windows.
- **Wykonanie.** Podpiąć `Lab 3 → Rozciąganie histogramu…` do tego samego
  `OperationsWindow` i tej samej operacji. Po otwarciu z nowego wpisu
  wyświetlić formularz w trybie tej operacji z od razu dostępnymi
  czterema polami ręcznego zakresu. Wykorzystać istniejącą LUT
  oraz obsługę wyniku. Ustalić w formularzu ręcznym
  `p1 < p2`, `q3 < q4`, wszystkie granice w `0–255`. Obecna automatyczna
  obsługa stałego obrazu wchodzi do regresji. Użytkownik określa oba
  zakresy niezależnie, co pozwala też zawęzić i przesunąć zakres jasności.
- **Odbiór.** Dla `[0,80,100,120,250]` i powyższych zakresów wynik to
  `[10,10,60,110,110]`. Zademonstrować drugi zakres, błędną kolejność i
  przypadek obrazu stałego. Otworzyć histogram źródła i wyniku przez istniejącą
  akcję oraz zapisać wynik w Windows. [Kod punktowy](../app/src/apo/algorithms/point.py#L67)

## Z2. Segmentacja — 4 pkt

### L3-002 — progowanie dwoma progami

- **Założenie.** W3 na str. 5 pokazuje binarny wariant przedziałowy oraz wariant
  zachowujący szarości. Na potrzeby maski przyjmujemy pierwszy wariant
  z obydwoma końcami w przedziale. W3 na str. 6 pokazuje także przykład
  złożenia funkcji bibliotecznych z inną konwencją dolnej granicy. W protokole
  podajemy bezpośrednio przyjętą nierówność.
- **Algorytm.** Przyjąć `0 ≤ t1 ≤ t2 ≤ 255`. Zbudować 256-elementową LUT,
  która przypisuje 255 dla `t1 ≤ piksel ≤ t2` i 0 poza przedziałem.
  Użyć istniejącego `apply_mapping`. Równe progi oznaczają wybór jednego
  poziomu jasności.
- **Obsługa.** Jeden niemodalny formularz z dwoma polami liczbowymi w zasięgu
  wzroku i dwoma oznaczeniami na ręcznym `HistogramPlot`. Rozszerzenie wykresu
  powinno obsługiwać dotychczasowy pojedynczy znacznik LAB1. Przycisk
  `Wykonaj - nowy obraz` emituje UUID dokumentu i obie wartości.
- **Odbiór.** Sprawdzić `[t1-1,t1,t2,t2+1]`, `[0,255]`, równe progi,
  odwróconą kolejność i wywołanie na obrazie A przy otwartym obrazie B.

### L3-003 — automatyczny próg Otsu

- **Algorytm.** Ponownie wykorzystać ręczny histogram 256 poziomów.
  Przejść po progach `0–254`, aktualizując liczebność i sumę ważoną
  obu klas. Pominąć progi z pustą klasą i wybrać maksimum wariancji
  międzyklasowej. Przy równych wynikach wybrać najmniejszy próg. Dla obrazu
  o stałej jasności zwrócić próg równy tej jasności i pustą maskę. Wartości
  większe od progu oznaczają obiekt, zgodnie z konwencją progowania LAB1.
- **Obsługa.** Akcja bez formularza. Obliczyć próg oraz maskę w jednym
  przebiegu operacji w tle. Dodać próg do etykiety wyniku z tej samej pracy
  workera, tak aby użytkownik mógł zapisać parametry demonstracji.
- **Odbiór.** Maska dla obrazu o dwóch poziomach, przypadek remisu, obrazy stałe
  z jasnością 0 i 255 oraz demonstracja na obrazie dwumodalnym. Instrukcja LAB3
  wymaga jednego progu Otsu. [W3, str. 5–6](../docs/lectures/AlgorytmyPO-Z-2026_2027_3z4_W3seg_anal_grabcut_impating.pdf#page=5)

### L3-004 — próg adaptacyjny

- **Algorytm.** Liczyć `T = średnia lokalna - C` w wycentrowanym oknie
  o nieparzystym boku co najmniej 3. W3 pokazuje zwykłą średnią oraz średnią
  ważoną Gaussowsko. Implementować je jawnie w tej kolejności, z normalizacją
  wag Gaussa i powieleniem skrajnego piksela na brzegu. Porównywać jasność
  z lokalnym progiem przed zaokrąglaniem. Przy zwykłej polaryzacji
  `piksel > T` daje 255, a przy odwróceniu etykiety zamieniają się miejscami.
- **Obsługa.** Mały formularz, robocze wartości domyślne `Średnia, 11×11,
  C = 5, jasny obiekt`. Pole rozmiaru oferuje tylko nieparzyste wartości.
  Obliczenia po kliknięciu `Wykonaj - nowy obraz`.
- **Odbiór.** Przeliczyć środek i narożnik macierzy 3×3, sprawdzić obie metody,
  obie polaryzacje oraz niepoprawne parametry. Pokazać na obrazie z cieniem,
  dlaczego lokalny próg daje inny wynik od globalnego. Zmierzyć czas
  na typowym zdjęciu i ewentualnie przyspieszyć liczenie średniej za pomocą
  jawnych sum skumulowanych. [W3, str. 4–6](../docs/lectures/AlgorytmyPO-Z-2026_2027_3z4_W3seg_anal_grabcut_impating.pdf#page=4)

### L3-005 — kontrakt GraphCut

- **Wniosek z W3.** Wykład opisuje GraphCut jako podział obrazu szarego
  na obiekt i tło za pomocą minimalizacji energii. GrabCut jest opisany
  jako jego modyfikacja dla obrazu kolorowego. Dlatego dla `DEC-06`
  proponujemy klasyczny GraphCut z przekrojem źródło–ujście, zgodnie
  z nazwą zadania w PDF. [W3, str. 13–14](../docs/lectures/AlgorytmyPO-Z-2026_2027_3z4_W3seg_anal_grabcut_impating.pdf#page=13)
- **Kontrakt.** Wejście to szary obraz oraz rozłączne znaczniki obiektu i tła,
  przynajmniej jeden piksel każdej klasy. Na wyjściu jest maska o wymiarach
  obrazu. Propozycja kosztu przypisania to `-log((licznik[jasność]+1)/(N+256))`
  oddzielnie dla każdej klasy, gdzie `N` jest liczbą pikseli jej znacznika.
  Użyć czterech sąsiadów. Dla pary pikseli z różnicą jasności `d`
  proponowana kara za przecięcie to `lambda * exp(-d²/(2*sigma²))`,
  większa dla podobnych jasności. Przed implementacją ustalić wartości
  `lambda`, `sigma` i skalę kwantowania kosztów na podstawie małych prób.

### L3-006 — graf i solver przekroju

- Wierzchołek odpowiada pikselowi, a dwie krawędzie terminalne kodują koszty
  obiektu i tła. Sąsiedztwo koduje karę za różne etykiety. Koszt sprzeczny ze
  znacznikiem ma przewyższać sumę skończonych kosztów danego grafu.
- Zaimplementować maksymalny przepływ z grafem resztowym, np. algorytm
  Dinica, i odczytać maskę z wierzchołków osiągalnych ze źródła po zakończeniu.
  Ustalić kolejność przejścia i zaokrąglania kosztów dla powtarzalnych wyników.
- **Odbiór.** Na małym grafie porównać wynik z kosztem wszystkich możliwych
  przekrojów. Na obrazie z dwoma stałymi regionami sprawdzić granicę obiektu,
  zachowanie znaczników i jednakowy wynik przy ponownym uruchomieniu.

### L3-007 — zaznaczanie obiektu i tła

- Otworzyć jedno narzędzie związane ze źródłem. Dwie widoczne akcje
  `Zaznacz obiekt` i `Zaznacz tło` rysują rozróżnialną nakładkę w
  `ImageView`. Dodać `Wyczyść` i `Wykonaj - nowy obraz`. Na obrazie
  wyświetlać położenie znaczników w jego współrzędnych także po zoomie i panie.
- Domyślnie liczyć na całym obrazie. Jeśli pomiar ujawni problem czasu lub
  pamięci, udostępnić w tym samym widoku prostokątny obszar obliczeń z tłem
  poza nim. Dopuszczalny rozmiar i zachowanie na brzegu ROI udokumentować
  na podstawie pomiaru.
- **Odbiór.** Brak znaczników wyjaśniony obok akcji, uruchomienie workera
  tylko dla ważnego wejścia. Porównać dwie maski z wzorcami, sprawdzić
  zmianę aktywnego okna i zamknięcie źródła podczas pracy.

## Z3. Morfologia — 2 pkt

### L3-008–010 — zaakceptowane przez prowadzącą

Użytkownik potwierdził odbiór morfologii przez prowadzącą. Zakres zaakceptowany
obejmuje istniejący dialog `Lab 3 / Morfologia…`, cztery operacje i dwa
elementy 5×5. Zadanie LAB3 Z3 jest zamknięte.

Cztery bezpośrednie pozycje menu, po jednej dla każdej operacji, są opcjonalnym
usprawnieniem na etapie dopracowania nawigacji. Scenariusze z maską przy
brzegu i zapisem wyniku można wykorzystać w regresji LAB3.
[Instrukcja i odbiór](../docs/LAB3_MORFOLOGIA.md) · [Dziennik decyzji](../docs/decisions/decision-log.md)

## Z4. Szkieletyzacja — 1 pkt

### L3-011 — szkielet z maski binarnej

- **Algorytm.** Ręczne iteracyjne pocienianie Zhanga–Suena jako wariant
  opisany w W2, str. 14. Pracować na kopii maski z pierścieniem tła,
  sprawdzać ośmiu sąsiadów, oznaczać usunięcia przed ich zastosowaniem
  w każdej z dwóch faz i zakończyć po przebiegu bez zmian. Zwrócić maskę
  w wymiarach źródła i w tym samym kodowaniu `0/1` albo `0/255`.
- **Obsługa.** Polecenie bez parametrów. Przy obrazie z poziomami pośrednimi
  wskazać, że funkcja działa na masce uzyskanej np. przez Otsu lub dwa progi.
- **Odbiór.** Pusta maska, pojedynczy punkt, cienka linia, prostokąt,
  rozwidlenie, pętla z otworem oraz obiekt dotykający brzegu. Sprawdzić
  zakończenie, przynależność pikseli szkieletu do źródła, idempotencję oraz
  zachowanie spójności na wzorcach. Osobno ustalić i przetestować zachowanie
  bardzo małych figur, w tym pełnego bloku 2×2.
  [W2, str. 13–14](../docs/lectures/AlgorytmyPO-Z-2026_2027_2z4_W2.pdf#page=13)

## L3-012 i L3-013 — materiały i odbiór

Zebrać obraz wejściowy, maskę wzorcową, parametry i wynik dla każdej metody
segmentacji. Dla morfologii i szkieletu przygotować kontrolowane figury i
opisać wpływ wybranego elementu albo sąsiedztwa. Dodać scenariusz demo
`Obraz szary → Otsu → Otwarcie → Szkieletyzacja` oraz osobny przykład GraphCut.
Po regresji LAB1/2, testach repozytorium i ręcznym smoke Windows uaktualnić
backlog i macierz wymagań. Wydanie `v0.3.0` jest etapem odbioru.

**Planowane miejsca zmian.** Implementacje Z2 w modułach algorytmów
segmentacji, Z4 w osobnym module algorytmu, orkiestracja w `apo.application`.
`ImageWindow` udostępnia akcje, `WindowManager` wiąże je z dokumentem i
workerem, `OperationsWindow`, `Lab3Window` i `HistogramPlot` obsługują
istniejącą prezentację. Testy liczbowe działają bez Qt. W GUI testujemy
powiązanie ze źródłem, walidację, powstanie wyniku i zamknięcie okien.
