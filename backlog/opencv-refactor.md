# Uproszczenie algorytmów z OpenCV

OpenCV jest dopuszczone od LAB2 zad. 2, w tym w całym LAB3 i LAB4.
LAB1 i LAB2 zad. 1 zachowują ręczne algorytmy. Podstawą jest instrukcja
po zad. 1 na str. 1 PDF LAB2 i doprecyzowanie jej zakresu przez użytkownika.
W3, str. 5–6, pokazuje progowanie dwoma progami, Otsu i wywołania OpenCV.
Punktacja i zakres zadań wynikają z oryginalnych instrukcji.
[DEC-10](../docs/decisions/decision-log.md) · [PDF LAB2](../docs/LAB2_APOZ2026_2027.pdf#page=1) · [W3, str. 5–6](../docs/lectures/AlgorytmyPO-Z-2026_2027_3z4_W3seg_anal_grabcut_impating.pdf#page=5)

## 1. L3-014 — dwa progi przez `cv2.inRange`

**Status `ACCEPTED` po weryfikacji technicznej.**

1. Przenieść `threshold_range` z `apo.algorithms.point` do
   `apo.algorithms.segmentation`. W tym module trzymać algorytmy progowania
   LAB3. Zachować walidację niepustej szarości `uint8` i warunku
   `0 <= t1 <= t2 <= 255`. Przekazać granice bezpośrednio do
   `cv2.inRange(pixels, t1, t2)` i usunąć ręczną LUT tej funkcji.
   Zachować ręczny histogram i wspólną LUT LAB1.
2. Przepiąć import w `WindowManager` oraz istniejące testy. Zachować
   akcję `Lab 3 → Progowanie dwoma progami…`, histogram i zaznaczenie
   przedziału w tym samym oknie oraz powiązanie ze źródłowym `document_id`.
   Wynik `uint8` 0/255 otwiera się w osobnym oknie przez obecny worker.
3. Powtórzyć test `[79,80,120,121] → [0,255,255,0]` dla granic 80 i 120,
   test równych i skrajnych granic, maski 1×1 i błędnych danych.
   Sprawdzić niezmienność źródła i zapis PNG z poziomu menu.

Bieżące OpenCV 5.0.0 zwróciło oczekiwany wynik dla obu końców przedziału
oraz dla obrazu 1×1. Dotychczasowy odbiór funkcjonalny zapisano w `L3-002`.
[OpenCV inRange](https://docs.opencv.org/4.x/d2/de8/group__core__array.html)

## 2. L3-015 — Otsu przez `cv2.threshold`

**Status `ACCEPTED` po weryfikacji technicznej.**

1. Przenieść `threshold_otsu` do tego samego modułu LAB3. Po walidacji
   wywołać `cv2.threshold(pixels, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)`.
   Zwrócić próg jako `int` i maskę z biblioteki. Usunąć ręczny wybór progu
   z tej ścieżki. Akcja nadal uruchamia się bez parametrów, a próg pojawia
   się w nazwie wyniku za pośrednictwem obecnego `LabeledImageResult`.
2. Dla obrazu jednolitego zachować dotychczasowe zachowanie. Użyć
   `cv2.minMaxLoc` i przy równym minimum i maksimum zwrócić tę jasność
   jako próg oraz czarną maskę. Przykład `[42,42,42]` ma dalej dawać
   `t=42` i `[0,0,0]`. Bez tej obsługi OpenCV zwróciło `t=0`
   i białą maskę.
3. Przy dwóch progach o takiej samej maksymalnej wariancji obowiązuje
   próg zwrócony przez OpenCV. Dla `[0,100,200]` ręczny kod dawał `t=0`,
   a OpenCV 5.0.0 dało `t=100`. Oba podziały mają tę samą wariancję
   międzyklasową, lecz mają różne maski. W regresji sprawdzić, czy próg jest
   optymalny na tym przykładzie i czy maska zgadza się z regułą `piksel > t`.
4. Powtórzyć testy obrazu dwumodalnego, jednolitego, remisu, granicy 254/255
   i błędnych danych. Sprawdzić próg i zapis z dwóch osobnych okien źródła.
   Odbiór Windows w `L3-003` dotyczy wynikowej wersji funkcji.

[OpenCV threshold i adaptiveThreshold](https://docs.opencv.org/4.x/d7/d1b/group__imgproc__misc.html)

## 3. Pozostałe zadania LAB3

| Ticket | Sposób realizacji | Warunek odbioru |
|---|---|---|
| `L3-001` · rozciąganie | Używać wspólnego ręcznego `stretch_linear`. To ta sama funkcja, której potrzebuje LAB1. | Cztery granice, dotychczasowe obcięcie i mapowanie oraz histogramy i zapis. |
| `L3-004` · adaptacyjne | `cv2.adaptiveThreshold` z metodą średniej lub Gaussa, `maxValue=255`, nieparzystym oknem od 3, parametrem C i polaryzacją. Jeden formularz. | Wzorce dla obu metod i polaryzacji, brzeg powielony zgodnie z API, graniczne jasności, przykład z cieniem. Wzorce liczbowe uwzględniają sposób zaokrąglania OpenCV. |
| `L3-005–007` · segmentacja grafowa | W `DEC-06` rozstrzygnąć wariant. W3 rozróżnia klasyczny GraphCut dla szarości od GrabCut. Klasyczny wariant wymaga przekroju s/t o ustalonych kosztach. Jeśli GrabCut jest akceptowany, użyć `cv2.grabCut` w trybie `GC_INIT_WITH_MASK`. Dwa pędzle oznaczają obiekt i tło. | Zgodność metody z zadaniem, zachowanie znaczników, walidacja obu klas i maska 0/255 w osobnym oknie. Dla GrabCut przygotować obraz BGR `uint8` i wybrać jako obiekt klasy `GC_FGD` oraz `GC_PR_FGD`. |
| `L3-008–010` · morfologia | Istniejące OpenCV i odebrany dialog z operacjami na krzyżu lub prostokącie 5×5. | Do regresji zachować neutralny brzeg, format maski, wynik w nowym oknie. |
| `L3-011` · szkielet | Bieżące `opencv-python` nie udostępnia `cv2.ximgproc.thinning`. Bazowy plan używa Zhanga–Suena opisanego w W2. Biblioteczny wariant można zastosować po decyzji o zastąpieniu pakietu wariantem contrib i sprawdzeniu wersji wykonywalnej. | Pętla, rozwidlenie, cienka linia, brzeg, obiekt 2×2 i kodowanie 0/1 lub 0/255. |

Próba z pętlą erozji i otwarcia w stylu legacy zostawiła blok 2×2 w środku
szkieletu pełnego kwadratu 4×4. Wybór takiego szkieletu wymagałby osobnych
kryteriów demonstracyjnych dla Z4.
[W2, str. 14](../docs/lectures/AlgorytmyPO-Z-2026_2027_2z4_W2.pdf#page=14) · [W3, str. 13–14](../docs/lectures/AlgorytmyPO-Z-2026_2027_3z4_W3seg_anal_grabcut_impating.pdf#page=13) · [OpenCV thinning](https://docs.opencv.org/5.0/main_modules/ximgproc_8hpp.html)

## 4. LAB4 od razu z OpenCV

| Ticket | Sposób realizacji | Warunek odbioru |
|---|---|---|
| `L4-001` · obiekt | `cv2.connectedComponentsWithStats` z sąsiedztwem 8 i statystykami obszaru. Zachować wybór jednej składowej lub całej maski w tym samym oknie. | Dwukropek jako całość, dwie osobne składowe, piksele po przekątnej, tło i obie polaryzacje. |
| `L4-002–004` · cechy | `cv2.moments(mask, binaryImage=True)`, pole ze statystyk lub `cv2.countNonZero`, otoczka z narożników pikseli przez `cv2.convexHull` i `cv2.contourArea`. Obwód krawędziowy liczyć jako `4*A - 2*liczba_par_bokiem`. Jeśli `DEC-07` wybierze obwód euklidesowy, ustalić sposób liczenia konturów i otworów dla `cv2.arcLength`. | Ręczne wartości kontrolne dla prostokąta, piksela i ramki. Porównanie masek 0/1 i 0/255 oraz przesuniętego obiektu. |
| `L4-005–006` · eksport i przykłady | W jednym oknie wynik cech i przycisk `Zapisz CSV…`. Zachować format dla polskiego Excela i przykłady figur oraz znaków. | Eksport zgodny z tabelą, próba importu i weryfikacja jednostek. |
| `L4-007–008` · drugie zadanie | Propozycja do `DEC-08` to `cv2.HoughLines` na mapie krawędzi, z krokiem 1 px i 1°. Jeśli wybrany zostanie inpainting, użyć `cv2.inpaint` z maską ubytku, np. `INPAINT_TELEA`. Jedna pozycja menu odpowiada wybranej metodzie. | Dla Hougha testy orientacji, granicy liczby głosów i braku detekcji. Dla inpaintingu test rysy, walidacja maski i zachowanie pikseli poza ubytkiem. |

[Szczegóły LAB4](lab-04.md) · [OpenCV analiza kształtów](https://docs.opencv.org/4.x/d3/dc0/group__imgproc__shape.html) · [OpenCV Hough](https://docs.opencv.org/5.0/js_tutorials/js_imgproc/js_houghlines/js_houghlines.html)

## Wyniki odbioru L3-014 i L3-015

- Natywny smoke Windows `QT_QPA_PLATFORM=windows` i kontrakt `O programie`
  przeszły razem 8 testów. Smoke obejmował akcje z menu, zachowanie
  histogramu dwóch progów, źródłowy dokument, próg Otsu w nazwie wyniku
  i zapis oraz odczyt PNG.
- Porównanie dwóch progów sprawdziło 32 896 domkniętych przedziałów dla
  wszystkich 256 jasności. Porównanie z wcześniejszym kodem potwierdziło
  identyczne maski obu metod dla `bimodalny.png`, `rice.bmp` i
  `bmp_bw_lena.bmp`. Progi Otsu wyniosły odpowiednio 42, 132 i 117.
- Qt offscreen z wyłączeniem dwóch plików W2 zaliczyło 198 testów.
  Pełny pytest zatrzymuje się podczas kolekcji na istniejącym braku
  `kirsch_filter` z LAB2. Ruff i format przechodzą dla modułu segmentacji
  i testów obu progowań. Pełne kontrole Ruff, formatu i Pyright mają
  istniejące błędy.

## Kolejne etapy

- Dalej obowiązuje kolejność szczegółowego backlogu. W LAB2 zad. 2–5
  sprawdzać istniejące przetwarzanie i wymagania W2 w `L2-015`. Filtry,
  mediana i Canny już korzystają z OpenCV, a krótkie operacje bitowe mogą
  pozostać przy obecnych operatorach NumPy.
- Ręczny odbiór funkcji `L3-003` wpisujemy w ramach odbioru LAB3.
