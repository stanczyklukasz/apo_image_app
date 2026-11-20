# Reverse engineering — projekty referencyjne

Oba przykłady są **inspiracją i materiałem porównawczym**, a nie źródłem wymagań. Wspólny wzorzec: oddzielne okna wyników, menu laboratorium i obsługa standardowych obrazów; architektura nie jest odpowiednia do bezpośredniego kopiowania.

## StudentProject.py (ok. 2850 linii, Tkinter)

Zidentyfikowane moduły klas menu: `MenuBarFile`, `MenuBarLab1`, `MenuBarLab2`, `MenuBarLab3`, `MenuBarLab4`, `MenuBarLab5`, `MenuBarFinal`. Funkcjonalności widoczne w kodzie:

- otwieranie/zapis i przełączanie wielu okien w `tk.Toplevel`;
- histogram szarości/kolorowy, ręczne zliczanie, ale słupki automatycznie rysowane przez **`matplotlib.pyplot.bar()`** — obecnie niedopuszczalne;
- liniowe rozciąganie, equalizacja, negacja, pojedyncze i podwójne progowanie, posteryzacja/kwantyzacja;
- wygładzanie, Gauss, Laplacian, Sobel, Canny, wyostrzanie, kierunkowa detekcja, mediana, ogólny sąsiedztwowy filtr;
- działania na dwóch obrazach: dodawanie, odejmowanie, przenikanie/blend, AND/OR/NOT/XOR;
- morfologia i szkieletyzacja, Otsu/adaptive i watershed, dodatkowo funkcje spoza aktualnego PDF.

Istotne ograniczenia/antywzorce na poziomie kodu:

- globalny stan obrazu (`loaded_image_data`, `edited_image_data`, `cv2_image`) jest wspólny dla wielu okien — ryzyko niewłaściwych operandów i utraty spójności;
- używa gotowych metod `cv2.blur`, `cv2.GaussianBlur`, `cv2.Laplacian`, `cv2.Sobel`, `cv2.Canny`, `cv2.filter2D`, a LAB1 z4–5 i LAB2 z1 wyraźnie nie zezwalają na gotowe procedury;
- Sobel liczy `sobelx` i `sobely`, lecz funkcja zwraca **tylko** `sobelx`, co nie jest właściwym połączonym gradientem;
- osiem masek z `image_edge_detection` jest przypisanych do zmiennej `img_prewitt`, a PDF LAB2 wymaga **Kirscha** — nie mylić filtrów;
- wyświetlanie odbywa się w wielu oknach i powtarza niemal tę samą logikę przy każdej operacji; trudna obsługa wyjątków i testowanie GUI;
- zakres nie jest 1:1 zgodny z PDF LAB1–4; nie widać pełnego i zgodnego GraphCut oraz kompletnego LAB4 wektora cech.

## `apo_od_dd.zip` / `apo/projekt.py` (651 linii, Tkinter)

Zidentyfikowane funkcje:

- otwieranie, zapisywanie, duplikowanie, kilka okien, zoom 10/20/25/50/100/150/200%; każdy zoom powstaje przez zapis przeskalowanego pliku;
- histogram ręcznie liczony pętlami i rysowany przez `tkinter.Canvas.create_line` z **własnym normowaniem**; oddzielne R/G/B — cenna inspiracja zgodna z duchem LAB1 z3;
- ręczna negacja, podwójny próg, próg binarny z suwakiem, próg z zachowaniem części poziomów szarości, gamma, liniowe rozciąganie, equalizacja;
- obrazki testowe i ikony przycisków.

Ograniczenia:

- absolutne ścieżki `C:\\Users\\...\\Desktop\\apo\\...` do ikon, obrazów pośrednich i zoomu — nieprzenośne;
- `zoom` tworzy nowe pliki PNG i modyfikuje rozmiar pikselowy zamiast transformować widok;
- globalny `openedFilePath` i lista okien; brak spójnego modelu wielu operandów;
- część progów ma wartości na stałe w kodzie (`p1=117, p2=190`), co nie spełnia wymogu parametrów zadawanych przez użytkownika;
- `numpy.arange/reshape` używane do tworzenia buforów naraża dtype i zakres; parametry i walidacje do poprawy;
- brak większości zakresu LAB2–4 oraz formalnej strategii testów/packagingu.

## Czego nie przenosimy

- Tkinter jako framework — zostaje PySide6.
- Gotowych procedur OpenCV w miejscu obowiązkowych algorytmów.
- `matplotlib.bar` do zaliczeniowego histogramu.
- Pływających okien z `mainloop()` dla każdego obrazu, plików tymczasowych na każdy zoom.
- Globalnego „ostatnio wczytanego obrazu” zamiast identyfikatorów dokumentów.

## Co wykorzystujemy jako inspirację

- Ergonomiczne udostępnianie większości wymaganych operacji w menu.
- Ręcznie narysowany histogram jako prosty, audytowalny algorytm (w nowym projekcie przez `QPainter`).
- Jeden widok oryginału i osobny wynik, rozbudowane tryby porównania.
- Suwak progu z bieżącym podglądem.

W każdym przypadku kod źródłowy innej osoby służy do analizy, nie kopiowania bez weryfikacji licencji i zgody autora.
