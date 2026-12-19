# LAB 2 - ściągawka funkcji i sposobu użycia

Materiał pomocniczy dla autora aplikacji. Źródło wymagań: `docs/LAB2_APOZ2026_2027.pdf`. Dokładna implementacja: `app/src/apo/algorithms/arithmetic.py`, `logic.py`, `filters.py`; menu i dialog: `app/src/apo/ui/image_window.py`, `lab2_window.py`.

## Obsługa wspólna

1. Otwórz w launcherze obraz szary 8-bitowy. Dla działania na dwóch lub większej liczbie obrazów otwórz także pozostałe, o tym samym rozmiarze.
2. W **oknie obrazu** wybierz akcję w menu **Arytmetyka i filtry**. Pełną listę otwiera **Wszystkie operacje…**. Gdy włączysz **Menu LAB**, wybieraj akcje w **LAB 2**, a operacje bitowe i konwersje masek znajdziesz w **Logika i maski**. Obraz, z którego uruchomiono narzędzie, to **A**.
3. Ustaw parametry i kliknij **Wykonaj - nowy obraz**. Nowe zgodne obrazy pojawiają się automatycznie na liście operandów.

## Zadanie 1 - arytmetyka bez OpenCV

| Opcja | Co robi? | Dlaczego jest? | Jak użyć? |
|---|---|---|---|
| Dodaj 2-5 obrazów | Dodaje odpowiadające sobie piksele od 2 do 5 obrazów. | PDF wymaga sumowania kilku operandów z wysyceniem i bez. | Otwórz 2-5 zgodnych obrazów. Wybierz od 1 do 4 dodatkowych z listy, ustaw wysycenie i wykonaj. |
| Dodaj liczbę całkowitą | Dodaje tę samą stałą do każdego piksela obrazu A. | PDF wymaga dodawania obrazu i liczby całkowitej. | Wpisz liczbę (może być ujemna), wybierz wysycenie i wykonaj. |
| Pomnóż przez liczbę całkowitą | Mnoży każdy piksel obrazu A przez podaną liczbę. | PDF wymaga mnożenia przez stałą. | Wpisz mnożnik i wybierz wysycenie. Przy wyłączonym wysyceniu mnożnik musi być nieujemny. |
| Różnica A - B | Odejmuje piksel obrazu B od odpowiedniego piksela A. W trybie ze znakiem szarość 128 oznacza zero, w trybie klasycznym wyniki ujemne są obcinane do zera. | PDF wymaga zwykłej różnicy. | Wybierz B i sposób pokazania wyniku. Pole **Kolejność** pozwala przełączyć na B - A. |
| Różnica bezwzględna \|A - B\| | Oblicza odległość wartości jasności bez znaku, np. \|80 - 160\| = 80. | PDF wymaga różnicy bezwzględnej jako osobnego wariantu. | Wybierz B i wykonaj; kolejność A/B nie wpływa na wynik. |

**Wysycenie (0-255)** jest widoczne tylko przy dodawaniu obrazów, dodawaniu stałej i mnożeniu przez stałą. Zaznaczone: wartości poniżej 0 ustawiamy na 0, powyżej 255 na 255. Odznaczone: program **przed działaniem** zawęża zakres operandów tak, aby suma lub iloczyn pozostały w granicach formatu 8-bitowego, zgodnie z uwagą do zadania 1. To nie jest niezabezpieczone przepełnienie uint8.

Przykład dla dodawania dwóch obrazów: przy A=200, B=100, z wysyceniem wynik to 255. Bez wysycenia kod redukuje operand A do 99 i B do 49, dając wynik 148 (`app/src/apo/algorithms/arithmetic.py`, `add_images`).

### Lena po mnożeniu przez 4

1. Otwórz [bmp_bw_lena.bmp](../resources/bmp_bw_lena.bmp). W oknie Leny wybierz **Arytmetyka i filtry → Mnożenie przez liczbę…**, ustaw **4**, zostaw zaznaczone **Wysycenie** i wykonaj operację.
2. Wróć do okna oryginalnej Leny i wybierz **Arytmetyka i filtry → Różnica A - B…**. Jako **Obraz B** wskaż wynik `Mnożenie ×4`. W trybie **Ze znakiem (0 = szarość 128)** widać różnice poniżej 128, bo B jest jaśniejszy od A.
3. Przełącz na **Klasyczna**. Dla A - B cały wynik będzie czarny. Zmień **Kolejność** na **B - A**, a różnice staną się jasne. **Różnica bezwzględna…** pokaże ich wielkość przy dowolnej kolejności.

Do porównania okien wybierz w launcherze **Okna → Ułóż obok siebie / siatka** albo **Ułóż kaskadowo**. Okna po ułożeniu działają w trybie zwykłym i dają się przesuwać za pasek tytułu.

## Zadanie 2 - operacje logiczne

| Opcja | Co robi? | Dlaczego jest? | Jak użyć? |
|---|---|---|---|
| NOT | Odwraca każdy bit jasności (dla uint8: wynik = 255 - p). | PDF wymaga negacji bitowej. | Wybierz NOT dla A i wykonaj. |
| AND | Ustawia bit w wyniku na 1 tylko wtedy, gdy występuje w obu pikselach A i B. | PDF wymaga AND. | Wybierz B i wykonaj. |
| OR | Ustawia bit, gdy występuje w co najmniej jednym pikselu. | PDF wymaga OR. | Wybierz B i wykonaj. |
| XOR | Ustawia bit, gdy bity A i B są różne. | PDF wymaga XOR. | Wybierz B i wykonaj. |
| Maska 0/1 na 0/255 | Zmienia wartości 1 na 255 (zera pozostają zerami). | PDF dodatkowo proponuje zamianę reprezentacji maski binarnej. | Użyj na obrazie zawierającym wyłącznie 0 i 1. |
| Maska 0/255 na 0/1 | Zmienia 255 na 1 (zera pozostają zerami). | PDF dodatkowo proponuje konwersję w przeciwną stronę. | Użyj na obrazie zawierającym wyłącznie 0 i 255. |

## Zadanie 3 - filtry i wykrywanie krawędzi

| Opcja | Co robi? | Dlaczego jest? | Jak użyć? |
|---|---|---|---|
| Wygładzanie… | Liczy sumę ważoną i dzieli przez sumę wag. | PDF wymaga trzech masek wygładzających. | Wybierz uśrednianie, filtr ważony albo Gaussa. Przy filtrze ważonym ustaw wagę środka `k`. Podgląd pokazuje całkowite wagi i dzielnik. |
| Wyostrzanie… | Dodaje odpowiedź Laplasjanu ze znakiem do obrazu wejściowego. | PDF wymaga trzech masek z W2. | Wybierz Laplasjan podstawowy, jedynkowy albo Laplasjan-Gauss 5×5. Jednolity fragment zachowuje jasność przy odbiciu. |
| Kirsch - detekcja kierunkowa… | Wykrywa krawędzie z użyciem jednej z ośmiu masek. | PDF wymaga ośmiu podstawowych kierunków. | Wybierz kierunek opisany nazwą i strzałką. Macierz pod listą pokazuje położenie dodatnich wag. |
| Sobel - detekcja krawędzi… | Pokazuje moduł składowej Gx, Gy albo moduł gradientu `sqrt(Gx^2 + Gy^2)`. | PDF wymaga dwóch prostopadłych masek. | Wybierz **Gx** dla krawędzi pionowych, **Gy** dla poziomych albo **Moduł Gx i Gy** dla obu. |

**Obsługa brzegów (3 sposoby):**

- **Stała wartość na brzegu wejścia** - przed filtracją wirtualne piksele poza obrazem otrzymują wartość `n`.
- **Stała wartość na brzegu wyniku** - po filtracji piksele brzegu wynikowego otrzymują `n`.
- **Odbicie lustrzane** - wirtualne piksele poza obrazem powstają przez odbicie obrazu (BORDER_REFLECT).

Parametr **Wartość n** dotyczy tylko wariantów stałych. Te trzy sposoby są wymagane przez LAB 2 dla operacji sąsiedztwa.

## Zadanie 4 - mediana

| Opcja | Co robi? | Dlaczego jest? | Jak użyć? |
|---|---|---|---|
| Mediana - wybierz rozmiar | Zastępuje piksel medianą z sąsiedztwa i dobrze usuwa szum impulsowy. | PDF wymaga okien 3x3, 5x5, 7x7 i 9x9 oraz wyboru sposobu obsługi brzegu. | Wybierz **Mediana**, rozmiar okna i strategię brzegów, następnie wykonaj. |

## Zadanie 5 - Canny

| Opcja | Co robi? | Dlaczego jest? | Jak użyć? |
|---|---|---|---|
| Canny - detekcja krawędzi | Wydobywa krawędzie obrazu, stosując dwa progi do rozróżniania silnych i słabych krawędzi. | PDF osobno wymaga detektora Cannyego. | Ustaw **Próg niski** i **Próg wysoki** (niski musi być mniejszy), a potem wykonaj. |

## Dlaczego lista jest długa?

Pełna lista ma 17 pozycji. Główne operacje porównawcze i cztery filtry z zadania 3 są dostępne bezpośrednio w obu układach menu.

## Ważna uwaga o OpenCV

Zadanie 1 musi być realizowane samodzielnie, bez procedur OpenCV. Instrukcja PDF dopuszcza OpenCV w dalszych zadaniach; aplikacja używa go w filtracji, medianie i Canny. Informacje o implementacji są w dokumentacji i kodzie, nie w formie długich komunikatów w oknie narzędzia.
