# Polityka implementacji algorytmów

Ten plik jest techniczną zasadą repozytorium: algorytmy dydaktyczne implementujemy jawnie, tak aby
można było pokazać i wyjaśnić każdy etap obliczeń.

## Reguła domyślna

Jeżeli zadanie laboratoryjne dotyczy implementacji algorytmu, produkcyjna wersja algorytmu ma być
napisana samodzielnie.

Oznacza to m.in.:

- jawne przejście po pikselach;
- jawne zliczanie wartości histogramu;
- jawne tworzenie LUT;
- jawne przejście po sąsiedztwie dla filtrów/morfologii;
- jawne obliczanie wartości wynikowej;
- czytelne potraktowanie brzegów, zakresów i przepełnień.

## NumPy

Dozwolone jako infrastruktura danych:

- `ndarray`;
- odczyt `shape`, `dtype`, liczby kanałów;
- utworzenie bufora wynikowego (`zeros`, `empty`, `full`);
- indeksowanie i przypisania skalarne;
- przygotowanie danych testowych i asercje.

Domyślnie niedozwolone w implementacji algorytmu dydaktycznego:

- `np.histogram`;
- `np.bincount`;
- `np.unique(..., return_counts=True)` jako histogram;
- wektorowe maski/`np.where` zastępujące wymagane przejście piksel po pikselu;
- funkcje konwolucji, mediany lub gotowe operacje, które wykonują istotę zadania.

## OpenCV

OpenCV może być używany do integracji lub jako implementacja referencyjna w testach, ale nie może
zastępować algorytmu wymaganego do samodzielnego napisania.

Wyjątek istnieje tylko, gdy aktualna instrukcja laboratorium lub użytkownik wyraźnie mówi, że dla
konkretnej operacji należy/można użyć gotowej funkcji OpenCV.

## Testy referencyjne

Dopuszczalne jest porównanie własnego wyniku z biblioteką referencyjną w teście, np.:

1. własna funkcja liczy wynik;
2. test osobno liczy wynik referencyjny;
3. test porównuje wyniki;
4. kod produkcyjny nie zwraca wyniku biblioteki referencyjnej.

## Czytelność ponad mikrooptymalizację

Na laboratoriach priorytetem jest transparentność algorytmu. W pierwszej wersji poprawny i prosty
kod z pętlami jest lepszy niż sprytna optymalizacja. Optymalizacje można dodawać później, o ile nie
zacierają wymaganej implementacji dydaktycznej.
