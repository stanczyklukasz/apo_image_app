# Źródła nadrzędne i rejestr rozbieżności

## Źródła normatywne

1. LAB1_APOZ2026_2027.pdf, strony 1–2; 5 zadań, 11 pkt.
2. LAB2_APOZ2026_2027.pdf, strony 1–2; 5 zadań, 9,5 pkt.
3. Lab3_APOZ2026_2027.pdf, strona 1; 4 zadania, 8 pkt.
4. Lab4_APOZ2026_2027.pdf, strona 1; 2 zadania, 5 pkt.
5. LAB5_APOZ2026_2027.pdf, strona 1; testy wzajemne / prezentacja / dokumentacja i osobna tabela oceny.
6. LAB6_APOZ2026_2027.pdf, strona 1; dokumentacja i przekazanie programu, kodu i wykonywalnej wersji.

Źródła wspomagające: wykład W1 (26.09.2026), W2 (10.10.2026), W3 (22.10.2026), `docs/requirements/algorithm-policy.md`, `AGENTS.md` oraz wzorce studenckie.

## Rozbieżności, które trzeba zachować w historii decyzji

| ID | Niespójność | Rozstrzygnięcie robocze |
|---|---|---|
| SRC-01 | `docs/requirements/lab-02.md` mówi o Prewitcie i dzieleniu przez liczbę, PDF LAB2 żąda 8 masek **Kirscha**, a arytmetyka nie wymienia dzielenia | Implementować Kirsch; dzielenie poza obowiązkowym zakresem |
| SRC-02 | Stare `lab-03.md`, `lab-04.md`, `lab-05.md`, `lab-06.md` są szkicami | Zastąpić specyfikacjami z aktualnych PDF |
| SRC-03 | W3 (strona 3) dopuszcza 3 opcje LAB4 zad.2: Hough/GraphCut/inpainting; PDF LAB4 podaje tylko Hough/inpainting | Wybrać **Hough** lub inpainting; GraphCut i tak obowiązuje w LAB3 zad.2 |
| SRC-04 | W3 (strona 2) opisuje LAB3 zad.2 jako 1,5 pkt, PDF LAB3 jako 4 pkt z GraphCut | Obowiązuje PDF LAB3: 4 pkt, 4 metody |
| SRC-05 | W1 wymienia gamma, wariant 5% przesycenia i inne warianty rozszerzania histogramu; PDF LAB1 żąda tylko rozciągania liniowego i selektywnej equalizacji | Nie traktować dodatków z W1 jako warunków LAB1 |
| SRC-06 | `StudentProject.py` rysuje histogram przez `plt.bar`, PDF LAB1 zabrania automatycznego generatora słupków | Bez `matplotlib.bar`, `QPainter.drawLine/drawRect` po samodzielnym normowaniu |
| SRC-07 | LAB2 zad.1 wyraźnie zabrania OpenCV; fragment pomiędzy zad.1/2 mówi o dołączeniu i korzystaniu z OpenCV | Obecna decyzja: LAB2 zad.1 bez OpenCV; po nim instrukcja wprost poleca OpenCV, więc w LAB2 zad.2–5 gotowe funkcje są dopuszczone; udokumentować użyte API |
| SRC-08 | W1 nazywa LUT zarówno histogramową tablicą liczników, jak i tabelą przekodowań; LAB1 wymaga edycji LUT, ale nie określa jej skutku dla obrazu | DEC-01 zamknięta: edycja kopii liczników histogramu obowiązkowa, mapa przekodowań jako osobny feature dodatkowy; źródłowe piksele niezmienione |
| SRC-09 | LAB1 zad.5 zawiera frazę „progowanie odwrotne z zachowaniem poziomów szarości”, wykład omawia kilka pokrewnych wariantów | DEC-02 zamknięta: projektowo `p<=t → p`, `p>t → 0`; definicja użytkownika, nie literalny wzór z PDF |
| SRC-10 | LAB3 mówi „GraphCut”, W3 opisuje także „GrabCut” | Nie utożsamiać tych algorytmów bez potwierdzenia; przyjąć ręczną segmentację grafową jako plan, z potwierdzeniem metody |
| SRC-11 | LAB2 zad.3 żąda 3 masek laplasjanowych „podanych w wykładzie”, W2 pokazuje różne zestawy | Przed zatwierdzeniem implementacji zapisać precyzyjne macierze z materiału W2 i pokazać je użytkownikowi w GUI |

## Granice uprawnień

- „OpenCV dostępne w środowisku” ≠ „OpenCV implementuje algorytm zaliczeniowy”.
- `np.ndarray` to pojemnik danych, nie licencja na gotowe `np.histogram`, `np.quantile`, `np.median`, `np.convolve`, `np.where` zamiast jawnego algorytmu.
- LAB2 zad.2–5 korzysta z jawnego polecenia PDF o dołączeniu i używaniu OpenCV. Zapisujemy API i źródło dla każdego algorytmu; zakazy LAB1/LAB2 z1 pozostają bez wyjątków. Przykłady z wykładów nie są automatycznym rozszerzeniem zakresu innych LAB.
- Projekty referencyjne są źródłem inspiracji i potencjalnych antywzorców; nie mogą zmieniać wymagań.
