# Polityka implementacji algorytmów

Ręczne algorytmy obowiązują w LAB1 i LAB2 zad. 1. Od LAB2 zad. 2,
w tym w LAB3 i LAB4, stosujemy OpenCV zgodnie z wymaganiami zadań.

## Reguła implementacji ręcznej

Gdy zadanie wymaga ręcznego algorytmu, produkcyjną implementację piszemy
samodzielnie.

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

Niedozwolone jako skróty w ręcznych algorytmach:

- `np.histogram`;
- `np.bincount`;
- `np.unique(..., return_counts=True)` jako histogram;
- wektorowe maski/`np.where` zastępujące wymagane przejście piksel po pikselu;
- funkcje konwolucji, mediany lub gotowe operacje, które wykonują istotę zadania.

## OpenCV

- **LAB1 i LAB2 zad. 1.** Algorytmy produkcyjne pozostają ręczne.
  OpenCV można stosować w integracji technicznej i jako wzorzec testowy.
- **LAB2 zad. 2–5, LAB3, LAB4.** Gotowe operacje OpenCV są dopuszczone.
  PDF LAB2 zawiera polecenie korzystania z OpenCV po zad. 1.
  Użytkownik potwierdził, że polecenie obejmuje także LAB3 i LAB4.
  Wybrana funkcja musi realizować metodę, parametry i wynik zadania.
  [DEC-10](../decisions/decision-log.md) · [Szczegóły polityki](../engineering/algorithm-policy-strict.md)

## Testy referencyjne

Dopuszczalne jest porównanie własnego wyniku z biblioteką referencyjną w teście, np.:

1. własna funkcja liczy wynik;
2. test osobno liczy wynik referencyjny;
3. test porównuje wyniki;
4. kod produkcyjny nie zwraca wyniku biblioteki referencyjnej.

## Czytelność ponad mikrooptymalizację

W zadaniach ręcznych każdą fazę obliczeń da się wyjaśnić na małym przykładzie.
Przy OpenCV dokumentujemy wywołanie, zakres i typ danych, parametry, reguły
brzegowe i test wyniku.
