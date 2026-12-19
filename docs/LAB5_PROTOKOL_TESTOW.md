# Protokół prób wzajemnych LAB5

Testowana aplikacja to APO Studio na Windows, wersja bazowa `f916360` z porządkami
w tekstach interfejsu. Scenariusze odtworzono z menu okien obrazu. Kryteria
pochodzą z [PDF LAB5](LAB5_APOZ2026_2027.pdf) i formularza
`APO studia niestacjonarne 2026-2027.doc` w katalogu `_testy_prowadzacej`.

## Porównanie referencyjne

**Pozycja 3 formularza to 44 800 / 44 800 zgodnych pikseli (100%).** Otworzyłem
`01_5_rozciaganie.tif` i `02_5_equalizacja.tif`. W menu **Arytmetyka i filtry**
wybrałem **Różnica bezwzględna…**, a następnie zapisałem i ponownie odczytałem
[03_01_02_5_roznica.png](test-results/lab5/03_01_02_5_roznica.png). Porównanie jest dokładne względem
`03_01_02_5_roznica.tif`. Klasyczne A - B daje 7,607%, a klasyczne B - A
95,621%, więc w tym wierszu właściwa jest różnica bezwzględna.

Pozostałe próby wykonałem z danymi zastępczymi. Paczka nie zawiera wejść
`1.tif`, `2.tif`, `3.tif`, `5.tif` ani zdjęcia kotka `6.png` lub `6.tif`.
Dla pozycji 7 brakuje też wskazanego pliku `01_3_rozciagniecie`. Plik
`01_5_rozciaganie.tif` ma inny rozmiar niż wzorzec pozycji 7. Obrazy w
katalogu PPG to osobna próbka o rozmiarze 256 × 256 px. Wszystkie 19 plików
referencyjnych TIFF/BMP dało się odczytać. Wartości z prób zastępczych
nie są podstawą do naliczenia punktów za zgodność z referencją.

## Próby formularza

| Nr | Operacja | Sprawdzenie i wynik |
|---|---|---|
| 0 | Histogram obrazu 3 | Na zastępczej rampie 0–255 GUI pokazało średnią i medianę 127,50 oraz odchylenie standardowe 73,90. Wartości zgodne z niezależnym wyliczeniem. |
| 1–2 | Rozciąganie i equalizacja obrazu 5 | Na zastępczym obrazie o zakresie 64–191 oba wyniki wykorzystały 0–255 i zgadzały się z tablicami kontrolnymi. |
| 3 | Różnica wyników 01 i 02 | **100% zgodności z oficjalnym wzorcem** dla różnicy bezwzględnej. |
| 4 | Posteryzacja obrazu 3 | Ustawienie 3 poziomów dało 0, 128 i 255 oraz zgadzało się piksel w piksel z tabelą kontrolną. |
| 5 | Dwa progi 127 i 200 | Maska odpowiada przedziałowi domkniętemu 127–200. Odwrócona kolejność progów blokuje wykonanie. |
| 6 | Otsu | Na rampie próg 127 i poprawna maska. Wartość progu jest widoczna w nazwie wyniku przed zapisem. |
| 7 | Zakres wyjściowy 0–127 | Ustawienie wejścia 0–255 i wyjścia 0–127 dało wynik zgodny z przeliczeniem liniowym. |
| 8 | Mediana 5×5 | Środek obrazu zgadza się z kontrolną medianą, a ramka szerokości 2 px ma wartość 0. |
| 9 | Zamknięcie, erozja, dylacja | Na kwadracie 8×8 px z elementem kwadratowym 5×5 uzyskałem odpowiednio 8×8, 4×4 i 12×12 px. Aplikacja używa wartości brzegowych 255 dla erozji i 0 dla dylacji. |
| 10–12 | AND, OR, XOR | Wszystkie trzy wyniki są zgodne z operacjami bitowymi na dwóch przesuniętych maskach 0/255. |
| 13 | Mapa obiektu z GraphCut | GrabCut na zastępczym obrazie RGB wydzielił zaznaczony obiekt i zapisał jego maskę bezstratnie do PNG. Ocena kotka wymaga wejścia z formularza. |
| 14 | Progowanie z zachowaniem szarości, próg 93 | Piksele ≤93 zachowały jasność, pozostałe przyjęły 0. |
| 15–16 | Sumy z wysyceniem i bez | Oba warianty na zgodnych rozmiarowo obrazach zgadzają się z kontrolnymi wynikami. Przy wyłączonym wysyceniu dwa obrazy są skalowane do 0–127 przed dodaniem. Wzorce z pozycji 9 i 16 mają różne rozmiary. Dla pary 3 i 1 trzeba potwierdzić właściwe wejścia lub uzgodnić wyrównanie wymiarów. |
| 17 | Dodanie 127 z wysyceniem | Wynik zgadza się z `min(p + 127, 255)`. Formularz wskazuje obraz 2, a załączony wzorzec nazywa się `17_3_dodanie_liczby.tif`. Warto potwierdzić wejście przed punktacją. |
| 18 | Pole, obwód, solidity | Kwadrat 8×8 px dał 64 px², 32 px i solidity 1. Pomiar w aplikacji korzysta z odsłoniętych boków pikseli. |

## Obsługa i odporność

- **Operandy i wynik:** trzy niezależne okna są widoczne jednocześnie po użyciu **Ułóż obok siebie / siatka**.
- **Histogramy:** histogramy źródeł i wyniku można otworzyć równolegle. Każde okno zachowuje powiązanie ze swoim obrazem.
- **Brzegi i cechy:** mediana ma jawne ustawienia brzegowe. Przy stałej ramce można podać `n`. W analizie kształtu wybór składnika zmienia podświetlenie i tabelę wszystkich wymaganych cech.
- **Zoom i odporność:** sprawdzone zostały skala 100%, dopasowanie i wyjście z pełnego ekranu. Próby na nieistniejącym lub uszkodzonym pliku oraz niezgodnym obrazie RGB nie przerwały pracy aplikacji.
- **Narzędzia prowadzącej:** SEEE otworzył okno. Proces PPG uruchomił się, ale próba startowa nie potwierdziła jego okna. Porównanie referencyjne powyżej wykonano numerycznie na odczytanych danych PNG/TIFF.

## Stan przed oceną

328 testów pełnego pytest i 26 testów z natywnymi oknami Windows przeszło.
Testy Windows obejmują również operacje spoza formularza, w tym Hougha i
eksport cech do CSV. Pełne kontrole Ruff i Pyright zgłaszają zaległe uwagi.

Do pełnej punktacji wzajemnej potrzebne są oryginalne obrazy wejściowe oraz
przeprowadzenie prób przez wyznaczoną osobę. Prezentację ocenia się osobno
według [PDF LAB5](LAB5_APOZ2026_2027.pdf).
Instrukcja zawiera mapę menu i przykłady. Zestaw zrzutów demonstracyjnych
oraz ocena prezentacji pozostają do odbioru.
