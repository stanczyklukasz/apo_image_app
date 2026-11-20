# Dokumentacja końcowa i scenariusz demonstracji

Ten przewodnik służy do zebrania dowodów już przy LAB1, by LAB5/6 nie wymagały odtwarzania całej historii.

## Katalog wynikowy na koniec

```
delivery/
  src/                  źródła, instrukcja odtworzenia `uv sync`
  bin/                  wydanie wykonywalne (docelowa platforma)
  docs/
    user-guide.pdf      instalacja, menu, formaty, skróty, przykłady
    technical.pdf       architektura, algorytmy, polityka bibliotek, testy
    test-report.pdf     scenariusze, wyniki, błędy i poprawki
  images/
    input/              własne obrazy testowe
    expected/           wynikowe referencyjne
  presentation/         slajdy lub scenariusz
  VERSION.txt
  MANIFEST.sha256
```

PDF-y są proponowanym formatem czytelnym dla prowadzącej; LAB6 wymaga dokumentacji, nie konkretnie PDF. Do repo źródłowego trzymać edytowalne Markdown i obrazy.

## Instrukcja użytkownika

1. Wymagania systemowe i uruchomienie.
2. Pliki BMP/TIF/PNG/JPG, znaczenie kanałów i ograniczenia 8 bit / RGBA.
3. Launcher i lista obrazów; niezależne okno obrazu z toolbar zoom: fit, 1:1, pełny ekran, dowolna skala, ruch i porównanie przez układanie okien.
4. Katalog operacji z parametrami, typami wejścia, interpretacją wyniku i przykładami.
5. Hist/LUT: pojęcia liczników, edytowalnej LUT, ręcznego wykresu i statystyk.
6. Menu, skróty, komunikaty błędów.
7. Zrzuty z aplikacji i FAQ — dlaczego obraz kolorowy nie pasuje do operacji szarości.

## Dokumentacja techniczna

- Diagram warstw i odpowiedzialności.
- Spis algorytmów z numerami LAB i odnośnikami do funkcji/testu.
- Wzory/rysunki masek/brzegi/normalizacja/zaokrąglenia, wyjaśnienie implementacji manualnej.
- Semantyka LUT histogram/transform, wynikowych dokumentów i cache.
- Architektura wątku i losów zadania.
- Dane demonstracyjne, ograniczenia i testy; zapis historii decyzji.

## Demo LAB1

Otwórz obraz dwumodalny i RGB, przełącz fit/1:1/fullscreen; otwórz trzeci obraz i porównaj obok siebie. Na docelowym GUI każde okno systemowe można niezależnie ułożyć; w przejściowym MDI pozostają te same wymagania PDF. Pokaż duplikację i zapis. Otwórz LUT, przewijaj, edytuj i przywróć. Histogram z ręcznie narysowanymi słupkami i statystykami. Rozciąganie, equalizacja, negacja, kwantyzacja i dwa progi ustawione na widocznym histogramie; zapisz wynik.

## Demo LAB2

Dwie i pięć operandów, błędny rozmiar → walidacja, suma z/bez saturacji. Logiczne dla maski i szarości. Trzy maski wygładzania, trzy Laplasjany, 2 prostopadłe Sobele, 8 Kirscha. Trzy polityki brzegowe na pokazowym obrazie. Mediana 3/5/7/9 i Canny.

## Demo LAB3

Mapowanie p1/p2 q3/q4, segmentacja dwoma progami/Otsu/adaptive/GraphCut, porównanie segmentacji. Erozja/dylacja/open/close z krzyżem i prostokątem 5x5. Szkieletyzacja.

## Demo LAB4

Zestaw znaków (! : ; , *), osobne komponenty i ich cechy; prezentacja metody obwodu i eksport CSV do Excela. Hough dla prostych o różnych kierunkach **jeżeli** zostanie wybrany; alternatywnie inpainting (LAB4 decyzja otwarta).

## LAB5 rubryka — przyporządkowanie dowodów

- Prezentacja do 10 pkt: organizacja, kompletność, sposób, zrozumienie założeń.
- Oprogramowanie do 25 pkt: struktura, komentarze, opisy zmiennych/parametrów, funkcjonalność GUI, walory graficzne, odporność na błędy.
- Dokumentacja do 15 pkt: organizacja, kompletność, obrazy demonstracyjne, screenshots i menu, szata graficzna.
- Ocena wzajemna testów do 12 pkt jest **odrębną pozycją** z LAB5. Nie sumować mechanicznie z opisem całej oceny bez potwierdzenia systemu punktów.

## Screenshot rules

Każdy istotny ekran: nazwa obrazu i operacji, parametry, oryginał i wynik, histogram. Nie robić zrzutów z konsolą pełną `print(pixels)`; wizualna spójność i reprodukowalny obraz demo.
