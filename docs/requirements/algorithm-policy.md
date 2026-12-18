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

Wyjątek jest już przyjęty dla LAB2 zad.2–5: po zad.1 PDF zawiera jawne polecenie użycia OpenCV. LAB2 zad.1 ma bezpośredni zakaz; LAB1 algorytmy (LUT, histogram, transformacje i punktowe) muszą być ręczne. Dla LAB3/4 sprawdzaj PDF zadanie po zadaniu. Szczegóły i cytowane źródło: `docs/engineering/algorithm-policy-strict.md` oraz `docs/decisions/decision-log.md`.

Aktualizacja LAB3 zad.3: użytkownik jawnie polecił zamienić `morphology.py` na
OpenCV. Dla tej jednej funkcjonalności dopuszczone są `getStructuringElement`,
`erode` i `dilate`; szczegóły w dzienniku decyzji. Jest to wyjątek na polecenie
użytkownika, nie domniemana zgoda z PDF ani zmiana zasad innych algorytmów.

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
