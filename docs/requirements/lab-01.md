# Laboratorium 1 — środowisko, histogram/LUT i operacje punktowe

Status: przygotowane jako robocza specyfikacja implementacyjna na podstawie materiałów wykładu 1.
Przed zajęciami/zadaniem zaktualizuj ten plik, jeśli prowadzący poda nowszą instrukcję.

## 1. Środowisko pracy z obrazami

Aplikacja powinna umożliwiać:

- wczytywanie BMP, TIF/TIFF, PNG i JPG/JPEG;
- zapisywanie obrazu;
- Save As;
- duplikowanie obrazu;
- jednoczesne wyświetlanie wielu obrazów, w tym operandów i wyniku;
- dopasowanie obrazu do okna;
- wyświetlenie w naturalnej rozdzielczości.

## 2. Histogram / LUT

Dla obrazów monochromatycznych i kolorowych:

- przygotować tablicową reprezentację histogramu (LUT/liczniki poziomów);
- zliczać wartości jawnie, piksel po pikselu;
- dla obrazu kolorowego obsługiwać kanały niezależnie;
- przygotować prezentację tablicy LUT;
- przygotować graficzną prezentację histogramu.

Wykres histogramu ma być zbudowany na podstawie policzonej tablicy; nie korzystaj z gotowej funkcji
rysującej histogram jako rozwiązania zadania. Sam interfejs graficzny może używać prymitywów
rysujących linie/prostokąty.

Do histogramu należy móc pokazać podstawowe informacje statystyczne wymagane przez aktualną
instrukcję (np. liczba pikseli, średnia, mediana, odchylenie — potwierdź dokładny zestaw na zajęciach).

## 3. Manipulacje histogramem

Zakres z materiałów obejmuje:

- liniowe rozciąganie histogramu;
- wariant z/bez przesycenia (w materiale: maksymalnie 5% pikseli dla wariantu z przesyceniem);
- nieliniowe rozciąganie (gamma/logarytmiczne — zgodnie z aktualną instrukcją);
- selektywne wyrównanie/equalizację implementowaną samodzielnie według algorytmu z wykładu.

Nie implementuj całego punktu 3 z góry, jeżeli prowadzący zleci tylko fragment.

## 4. Operacje punktowe jednoargumentowe

Zakres z materiałów:

- negacja;
- redukcja liczby poziomów szarości / ponowna kwantyzacja;
- progowanie binarne z progiem użytkownika;
- progowanie z zachowaniem poziomów szarości.

Parametry operacji powinny być możliwe do podania w GUI tam, gdzie zadanie tego wymaga.

## Kryteria implementacyjne

- Algorytmy z tego laboratorium są domyślnie implementowane ręcznie.
- `cv2.calcHist`, `np.histogram`, `np.bincount`, `cv2.equalizeHist` i analogiczne skróty nie są
  implementacją zadania.
- Każdy algorytm ma mieć test z małą macierzą wejściową i oczekiwanym wynikiem.
