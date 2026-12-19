# Specyfikacja algorytmiczna / decyzje implementacyjne

Dokument nie zastępuje PDF. Opisuje decyzje robocze i niejednoznaczności potrzebne do testów i kodu.

## LAB1

### Histogram

Dla obrazu `uint8` utwórz `counts[256][channels] = 0`, potem dla każdego `(y,x,c)` zwiększ `counts[int(p[y,x,c])][c]`. Wszystkie wartości liczbowe liczyć w szerszych typach (`int64`), z zachowaniem `sum(counts[:,c]) = H*W` (o ile kanał zliczany). Nie używać funkcji do automatycznego histogramu. `RGBA`: istniejący program pomija alfę i liczy RGB wszystkich pikseli; to założenie należy pokazać w UI.

Statystyki: `N=Σh[i]`, `mean=Σ(i*h[i])/N`, `median` ze skumulowanej liczby wystąpień (dwie środkowe wartości dla parzystej populacji), `variance=Σ((i-mean)^2*h[i])/N` i `std=sqrt(variance)`, `min/max` jako najmniejszy/największy poziom z h>0; ustalić czy odchylenie populacyjne czy z poprawką Bessela — propozycja populacyjne. Oddzielne kanały RGB, bez udawania „jednej jasności” bez określonej konwersji.

### Ręczny wykres

W widget `paintEvent` ręcznie odczytaj `max_count`, policz marginesy i przestrzeń, następnie dla każdego poziomu wyznacz pozycję oraz `normalized_height = (count/max_count)*Hplot` i narysuj linię/pionowy prostokąt `QPainter`. Statystyki i skala są podpisane. POC ma podobny wzorzec, ale należy przenieść tylko logikę prezentacji.

### Edycja LUT

`HistogramCounts` to prawdziwe liczniki źródła; `EditableHistogramDraft` to kopia wartości do edycji. `IntensityTransformLUT` to odrębna mapa poziom wejściowy → poziom wyjściowy. Tryb edycji powinien jawnie określać, co użytkownik edytuje i czy modyfikuje to obraz, oraz nie może niejawnie fałszować `HistogramCounts` dokumentu. Decyzja zamknięta (DEC-01): edycja roboczych liczników odświeża ręczny wykres i oznacza go jako **roboczy**, nigdy nie zmienia źródłowego obrazu; przywróć/recalculate odtwarza oryginalne liczniki. Transformacja jasności `p→q` jest drugim widokiem jako feature EXTRA (`L1-026`).

### Rozciąganie i equalizacja

Liniowe rozciąganie: `min/max` z niezerowych liczników, LUT mapuje `[min,max] → [0,255]` z jawnym zaokrągleniem i clippingiem, przypadek `min==max` zachowuje lub mapuje do ustalonej wartości (do potwierdzenia). Wygenerować nowy obraz.

Equalizacja wg W1 str. 7–8: utwórz histogram, CDF z ręcznej sumy skumulowanej, znajdź pierwsze `cdf_min>0`, przekształć `round((cdf[i]-cdf_min)/(N-cdf_min)*255)` po clamp. Gdy `N==cdf_min` (obraz stały), nie dziel przez zero. Źródło niezmienione. Należy określić politykę zaokrąglania i stałej wartości.

### Operacje punktowe

- negacja: `q=255-p` dla 8 bitów;
- redukcja/rekantyzacja: wybrana przez użytkownika liczba poziomów 2–256, jawne wyznaczenie przedziałów i wartości docelowych, przypadek 255 testowany;
- progowanie binarne: `p<=t→0`, `p>t→255` (W1 str.10); próg na histogramie; dodatkowo akceptować 0/255;
- progowanie odwrotne z zachowaniem szarości: **przyjęty wariant projektowy DEC-02** `p<=t→p`, `p>t→0`; to decyzja użytkownika, nie dosłowny wzór z PDF. Testy na `t-1`, `t`, `t+1`.

## LAB2

### Arytmetyka

Wyłącznie obrazy monochromatyczne zgodnej wielkości i typu. W obliczeniach używać szerokiego typu całkowitego. Dodawanie 2–5 obrazów, dodawanie/mnożenie przez liczbę, różnica i różnica bezwzględna. **Wysycenie** = obcięcie wyniku >255 do 255 (i <0 do 0, jeśli zapis jako uint8). **Bez wysycenia** nie może być `uint8` wrap-around: PDF wymaga uprzedniego zawężenia jasności operandów, np. do 1–127 dla dwóch obrazów lub mnożenia przez 2. Stosunek i regułę zawężenia określić w kontrakcie i testach. Różnicę ujemną przechowuj jako stan pośredni; reprezentacja obrazu wynikowego wymaga jawnego wyboru polityki (clamp/normalizacja).

### Logiczne

`not`, `and`, `or`, `xor` bit-po-bicie, operandy zgodnej wielkości i jednokanałowe. Odróżnić reprezentację maski bool/0–1 i klasyczną maskę uint8 0/255; konwersja 0/1 ↔ 0/255 z kontrolą wejścia. Dla poziomów szarości np. 127 & 64 testować rzeczywistą logikę bitów.

### Operacje sąsiedztwa

W LAB2 zad.3 **dozwolone** jest `cv2.filter2D` zgodnie z poleceniem PDF przed zad.2. Nie jest wymagane pisanie ręcznie całej konwolucji; należy natomiast świadomie dobrać maski, politykę brzegów, dtype pośrednie i sposób prezentacji. Własna jawna implementacja może być wariantem dodatkowym, nie obowiązkowym. Użytkownik wybiera konkretne maski:

- liniowe wygładzanie: uśrednienie, ważona, Gauss — współczynniki według W2;
- wyostrzanie: trzy maski Laplasjanu według W2 (wymagają podpisanej, testowanej listy dokładnych macierzy);
- Sobel: dwie prostopadłe maski Gx i Gy oraz jawne łączenie gradientów;
- Kirsch: osiem kierunkowych masek; **nie zastępować Prewittem**;
- brzegi: `BORDER_CONSTANT` z parametrem `n`, wynikowy brzeg stały `n`, `BORDER_REFLECT`; dokładna semantyka odbicia względem `cv.BORDER_REFLECT`.

Mediana: dla 3×3, 5×5, 7×7, 9×9 można użyć OpenCV. Należy jednak zapewnić trzy wymagane polityki brzegów, także gdy wybrana funkcja medianowa nie pozwala ustawić borderType (jawne przygotowanie otoczenia/padding, test narożników).

Canny (LAB2 zad.5): dopuszczamy `cv2.Canny` wg PDF; konieczne są parametry użytkownika i test z prostym konturem. W dokumentacji wyjaśniamy etapy z W2, **nie twierdzimy**, że napisaliśmy je ręcznie, jeśli korzystamy z biblioteki.

## LAB3

- mapowanie zakresów: `p1..p2 → q3..q4` z walidacją porządku i polityki obcinania poza zakresem;
- progowanie dwoma progami: potwierdzić wariant z W3 (binarny zakres w środku; wartości zewnętrzne 0) i granice `<=`;
- Otsu: manualnie iteruj po wszystkich progach na histogramie, minimalizując wariancję wewnątrzklasową lub maksymalizując międzyklasową; zdefiniuj tie-break;
- adaptacyjne: manualne lokalne średnie i opcjonalnie wagi Gaussa, rozmiar nieparzysty i parametr C, wyraźna polityka brzegowa;
- GraphCut: segmentacja oparta o s/t cut. GUI umożliwia definiowanie pewnego/przypuszczalnego tła i obiektu lub ROI; ręcznie konstruować graf i energię unarną/sąsiedztwa, implementować algorytm przepływu (np. Edmonds-Karp/Dinic) bez `cv2.grabCut`. **Do rozstrzygnięcia**, czy prowadząca oczekuje specyficznie iteracyjnego GrabCut z GMM; to nie to samo co ogólny GraphCut;
- morfologia na binarnych maskach z ręcznymi pętlami, kształty krzyż/kwadrat (prostokąt) 5×5; erozja, dylacja, otwarcie, zamknięcie; jawne otoczenie obrazu;
- szkieletyzacja: jawny algorytm iteracyjnego pocieniania ze sprawdzaniem warunków sąsiedztwa (np. Zhang–Suen lub wzorce W2 str.14), zakończenie po braku zmian; testy spójności/topologii i punktów końcowych.

## LAB4

Cechy obiektu binarnego według `DEC-07`. OpenCV etykietuje składowe
8-spójne, a użytkownik wybiera jedną składową albo całą maskę. OpenCV
liczy momenty zwykłe, centralne i znormalizowane do rzędu 3. Pole
to `m00`, a obwód to `4 * m00 - 2 * liczba_par_stykających_się_bokiem`.
Współczynniki to `aspectRatio=w/h`, `extent=area/(w*h)`,
`solidity=area/convex_hull_area` i `equivalentDiameter=sqrt(4*area/π)`.
Otoczkę liczymy na narożnikach kwadratów pikseli, więc ma dodatnie pole
także dla pojedynczego piksela.

CSV zawiera źródło, wybór, polaryzację i cechy. Stosuje UTF-8 z BOM,
separator średnik i przecinek dziesiętny. Jednostki są w nagłówkach
cech wymiarowych. [Wzorce oraz scenariusz pokazu](../LAB4_ZADANIE_1_POKAZ.md)

W LAB4 zad. 2 zgodnie z `DEC-08` stosujemy Canny z progami 50 i 150
oraz `cv2.HoughLines` z krokiem 1 px i 1°. Proste opisujemy równaniem
`ρ = x cosθ + y sinθ`. Formularz przyjmuje minimalną liczbę głosów
włącznie, więc do OpenCV przekazujemy próg o jeden mniejszy. Wynik
łączy szare krawędzie Canny i białe proste przycięte do granic obrazu.
[Scenariusz pokazu](../LAB4_ZADANIE_2_POKAZ.md)
