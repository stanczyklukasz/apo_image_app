# Laboratorium 2 — operacje wieloargumentowe, logiczne, konwolucja i krawędzie

Status: robocza specyfikacja na podstawie materiałów wykładu 1. Aktualna instrukcja zajęć ma
pierwszeństwo.

## Zakres roboczy

- operacje arytmetyczne na obrazach monochromatycznych;
- operacje logiczne na obrazach monochromatycznych/binarnych;
- filtracja konwolucyjna;
- detekcja krawędzi;
- filtr medianowy;
- włączenie OpenCV na etapie wskazanym przez prowadzącego.

## Operacje arytmetyczne

Materiał wymienia m.in.:

- dodawanie 2–5 obrazów, z kontrolą wysycenia/przekroczenia zakresu;
- dodawanie, dzielenie i mnożenie obrazu przez liczbę całkowitą;
- różnicę bezwzględną obrazów.

## Operacje logiczne

- NOT;
- AND;
- OR;
- XOR.

Przed operacją wieloobrazową waliduj zgodność wymiarów i wymagany typ obrazu.

## Operacje sąsiedztwa / filtry

Zakres materiałów obejmuje m.in.:

- maski wygładzające (średnia, ważona, Gauss);
- maski Laplasjanu;
- kierunkowe maski Prewitta;
- Sobel;
- medianę dla okien 3x3, 5x5, 7x7, 9x9;
- politykę obsługi pikseli brzegowych;
- Canny — potwierdź na zajęciach, czy dla tej operacji używamy gotowej funkcji OpenCV.

## Reguła biblioteczna

Nie zakładaj, że obecność OpenCV oznacza zgodę na zastępowanie nim każdego algorytmu. Dla każdej
operacji sprawdź aktualne wymaganie.
