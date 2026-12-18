# LAB3 — plan realizacji

[Plan główny](README.md) · [PDF LAB3, str. 1](../docs/Lab3_APOZ2026_2027.pdf) · [Specyfikacja repozytorium](../docs/requirements/lab-03.md) · [Refaktoryzacja OpenCV](opencv-refactor.md)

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
| Segmentacja GrabCut… | Zaznacz prostokąt i wykonaj. Wynik można dopracować pędzlami obiektu i tła. |
| Morfologia… | Odebrany dialog z wyborem spośród czterech operacji i podglądem elementu 5×5. |
| Szkieletyzacja | Od razu tworzy szkielet z maski binarnej. |

Wpisy Z2 używają tego samego menu obrazu. Regresja LAB1 obejmuje dotychczasowe
progowanie przy histogramie. Progowania LAB3 przyjmują obraz jednokanałowy
`uint8`. GrabCut jest także dostępny dla RGB i RGBA. Każda metoda Z2
zwraca jednokanałową maskę `0/255`.
Szkieletyzacja akceptuje także maski `0/1`. Jeśli wejście nie jest odpowiednie,
podajemy przyczynę w menu lub w krótkim komunikacie, np. „Najpierw utwórz maskę binarną”.

## Z1. Rozciąganie histogramu — 1 pkt

### L3-001 — potwierdzenie istniejącego zakresu i skrót z menu

- **Stan.** `ACCEPTED` na podstawie akceptacji użytkownika. Akcja
  `Lab 3 → Rozciąganie histogramu…` otwiera `OperationsWindow` w trybie
  ręcznym. Formularz ma cztery pola w zakresie `0–255`. Komunikat przy
  polach wyjaśnia naruszenie `p1 < p2` albo `q3 < q4` i blokuje wykonanie.
  Użytkownik określa oba zakresy niezależnie, co pozwala też zawęzić i
  przesunąć zakres jasności. Obliczenia wykonuje istniejąca ręczna LUT.
  [Kod punktowy](../app/src/apo/algorithms/point.py#L67)
- **Weryfikacja.** Test Qt offscreen potwierdza mapowanie
  `[0,80,100,120,250] → [10,10,60,110,110]` dla zakresów `80–120 → 10–110`,
  błędną kolejność granic, powiązanie ze źródłem, oba histogramy oraz zapis
  i ponowny odczyt PNG. Regresja LAB1 obejmuje także automatyczny zakres
  stałego obrazu. [Test GUI](../app/tests/test_lab3_ui.py)
- **Scenariusz regresji na pulpicie Windows.** Wykonać powyższy przykład i zawężenie
  `0–255 → 60–120`, pokazać komunikat dla równych granic, otworzyć oba
  histogramy i zapisać nowy obraz.

## Z2. Segmentacja — 4 pkt

### L3-002 — progowanie dwoma progami

- **Stan.** `ACCEPTED` na podstawie akceptacji użytkownika. Akcja
  `Lab 3 → Progowanie dwoma progami…` otwiera niemodalne narzędzie z dwoma
  polami, znacznikami i podświetleniem zakresu na ręcznym histogramie.
- **Algorytm.** Wariant binarny ze str. 5 wykładu W3. `cv2.inRange` przypisuje
  255 dla `t1 ≤ piksel ≤ t2` i 0 poza przedziałem. Progi spełniają
  `0 ≤ t1 ≤ t2 ≤ 255`, a równe progi wybierają jeden poziom jasności.
  Wynik to nowa maska `uint8` o wymiarach źródła.
  [Odbiór L3-014](opencv-refactor.md#1-l3-014--dwa-progi-przez-cv2inrange)
- **Weryfikacja.** Dla progów `80` i `120` przypadek
  `[79,80,120,121]` daje `[0,255,255,0]`. Testy obejmują wartości
  skrajne, równe i odwrócone progi oraz błędne wejście. Test Qt offscreen
  sprawdza oznaczenia, powiązanie ze źródłem i zapis maski PNG.
- **Scenariusz regresji na pulpicie Windows.** Zmienić progi przy widocznym histogramie,
  sprawdzić komunikat po odwróceniu progów i zapisać osobne okno wyniku.

### L3-003 — automatyczny próg Otsu

- **Stan.** `IMPLEMENTED_PENDING_WIN_GUI_QA`. Akcja `Lab 3 → Progowanie Otsu`
  tworzy maskę w osobnym oknie, np. `obraz.png - progowanie Otsu t=20`.
- **Algorytm.** `cv2.threshold` z `THRESH_BINARY | THRESH_OTSU` wyznacza próg
  i maskę. Przy remisie obowiązuje optymalny próg wybrany przez OpenCV.
  Dla obrazu stałego próg jest równy jego jasności, a maska jest czarna.
  Wartości większe od progu dostają 255, a reszta dostaje 0.
  [W3, str. 5–6](../docs/lectures/AlgorytmyPO-Z-2026_2027_3z4_W3seg_anal_grabcut_impating.pdf#page=5)
- **Refaktoryzacja.** Przypadki brzegowe i wyniki weryfikacji są w
  [odbiorze L3-015](opencv-refactor.md#2-l3-015--otsu-przez-cv2threshold).
- **Weryfikacja.** Testy obejmują obraz dwumodalny, stały, remis dwóch
  różnych podziałów i granicę `254/255`. Test Qt offscreen uruchamia akcję
  dla dwóch obrazów i sprawdza każdą nazwę, piksele i zapis maski PNG.
- **Odbiór na pulpicie Windows.** Uruchomić Otsu na obrazie dwumodalnym,
  porównać maskę ze źródłem i zapisać wynik.

### L3-004 — próg adaptacyjny

- **Stan.** `ACCEPTED` na podstawie akceptacji użytkownika. Automatyczny
  smoke Windows sprawdził uruchomienie z menu, walidację, pracę dla
  właściwego dokumentu oraz zapis i ponowny odczyt PNG.
- **Algorytm.** `cv2.adaptiveThreshold` oblicza maskę z maksymalną wartością 255,
  średnią zwykłą lub Gaussa, nieparzystym bokiem okna co najmniej 3
  i parametrem C. Dwie polaryzacje odpowiadają `THRESH_BINARY` oraz
  `THRESH_BINARY_INV`. Konwencję zaokrąglania i powielanie pikseli przy
  brzegu przyjąć z tej funkcji.
  [Dokumentacja adaptiveThreshold](https://docs.opencv.org/4.x/d7/d1b/group__imgproc__misc.html)
- **Obsługa.** Niemodalny formularz z wartościami domyślnymi
  `Średnia lokalna, 11×11, C = 5, jasny obiekt`. Krok pola rozmiaru to 2.
  Przy parzystej wartości przycisk wykonania jest nieaktywny, a formularz
  podaje poprawne przykłady. Po kliknięciu `Wykonaj - nowy obraz` worker
  tworzy osobny dokument z metodą, rozmiarem i C w nazwie.
- **Odbiór.** Przeliczyć środek i narożnik macierzy 3×3, sprawdzić obie metody,
  obie polaryzacje oraz niepoprawne parametry. Test nierównego oświetlenia
  sprawdza detekcję dwóch jasnych punktów w ciemnym i jasnym obszarze.
  Na odbiorze można pokazać tę samą różnicę w porównaniu z globalnym progiem.
  [W3, str. 4–6](../docs/lectures/AlgorytmyPO-Z-2026_2027_3z4_W3seg_anal_grabcut_impating.pdf#page=4)

### L3-005 — kontrakt GraphCut

- **Stan.** `ACCEPTED` jako decyzja projektowa. W3 rozróżnia GraphCut
  i jego wariant GrabCut, a na str. 14 podaje wywołanie `cv2.grabCut`
  i oba tryby inicjalizacji. Projekt realizuje GrabCut zgodnie z informacją
  użytkownika o dopuszczeniu tego wariantu.
  [DEC-06](../docs/decisions/decision-log.md) · [W3, str. 13–14](../docs/lectures/AlgorytmyPO-Z-2026_2027_3z4_W3seg_anal_grabcut_impating.pdf#page=13)

### L3-006 — GrabCut przez OpenCV

- **Stan.** `ACCEPTED` przez użytkownika. Testy porównują maski
  wyznaczone dla szarości, RGB i RGBA i sprawdzają zachowanie twardych
  znaczników po ponownym obliczeniu. W przykładzie RGB obiekt i tło mają
  tę samą jasność po konwersji do szarości.
- `GC_INIT_WITH_RECT` uruchamia pierwszą segmentację z prostokąta
  `(x, y, szerokość, wysokość)`. Zewnętrze prostokąta jest tłem.
  Inicjalizacja modeli wymaga co najmniej po 5 pikseli wewnątrz
  i na zewnątrz prostokąta.
- `GC_INIT_WITH_MASK` uruchamia kolejne obliczenie z poprzednią
  czteroklasową maską i poprawkami. `GC_FGD` oraz `GC_PR_FGD` dają 255
  w masce do zapisu, a `GC_BGD` i `GC_PR_BGD` dają 0.
  Oba modele są tablicami `float64` o wymiarach `1×65`.
- Obraz kolorowy trafia do OpenCV w kolejności BGR. Szarość jest
  powielana w trzech kanałach. Dla RGBA obliczenia wykorzystują RGB.
  [Dokumentacja i przykład OpenCV](https://docs.opencv.org/5.0/js_tutorials/js_imgproc/js_grabcut/js_grabcut.html)

### L3-007 — zaznaczanie obiektu i tła

- **Stan.** `ACCEPTED` przez użytkownika. Test natywnych okien Windows
  obejmuje prostokąt po powiększeniu, poprawki dwóch klas, zapis maski PNG
  i zamknięcie źródła podczas pracy.
- `Lab 3 → Segmentacja GrabCut…` otwiera okno dla wybranego źródła.
  Użytkownik rysuje prostokąt i klika `Wykonaj - nowy obraz`.
  Domyślnie ustawionych jest 5 iteracji.
- Po pierwszym wyniku można dorysować `Obiekt (zielony)` lub
  `Tło (czerwone)`. Każde wykonanie tworzy osobny dokument wynikowy.
  `Wyczyść` resetuje zaznaczenie, a nowy prostokąt rozpoczyna segmentację
  od początku. Zaznaczenie i pędzle pozostają w tych samych punktach obrazu
  po zmianie powiększenia.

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
  opisany w W2, str. 14. Zainstalowany pakiet nie zawiera
  `cv2.ximgproc.thinning`. Pracować na kopii maski z pierścieniem tła,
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
