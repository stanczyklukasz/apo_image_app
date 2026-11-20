# LAB2 — kanoniczna specyfikacja na podstawie PDF

Źródło: `docs/LAB2_APOZ2026_2027.pdf`; punktacja: **9,5 pkt**. To jest **wymaganie**, nie raport implementacji.

## Zakres i kryteria odbioru

### Z1, 2 pkt

Manualne operacje arytmetyczne: suma 2–5 obrazów (wysycenie/bez), dodanie i mnożenie przez całkowitą (wysycenie/bez), różnica i abs różnica; walidacja rozmiaru/typu. Bez procedur OpenCV.

### Polityka OpenCV dla LAB2

Zadanie 1 ma jawny zakaz OpenCV. W tej samej instrukcji, **po zadaniu 1, a przed zadaniem 2**, prowadząca poleca dołączyć i wykorzystywać OpenCV; dlatego zadania 2–5 mogą używać gotowych operacji OpenCV. Dla zad.3 i zad.4 poprawne maski oraz trzy polityki brzegu pozostają obowiązkowe. Odczyt pliku przez OpenCV jest dopuszczony także w LAB1. Zobacz `docs/engineering/algorithm-policy-strict.md`.

### Z2, 1 pkt

Bitowe NOT/AND/OR/XOR dla szarości i binarnych; zgodność rozmiaru i typu; maska 0/1 ↔ 0/255; własne dane.

### Z3, 5 pkt

Wybór masek: uśredniająca, ważona, Gauss; 3 maski Laplasjanu, Sobel Gx/Gy, 8 kierunkowych masek Kirscha; trzy polityki brzegów: BORDER_CONSTANT n, brzeg wyniku n, BORDER_REFLECT.

### Z4, 1 pkt

Mediana z wyborem 3×3,5×5,7×7,9×9 i każdą polityką brzegową z Z3.

### Z5, 0,5 pkt

Canny.

**Stan implementacji (20.11.2026):** L2-001..L2-014 dodane do kodu; testy algorytmiczne PASS, GUI Windows i pełne QA wciąż oczekują. Szczegóły w `docs/LAB2_IMPLEMENTATION_STATUS.md`. W tabeli poniżej status należy odczytywać z aktualnego `backlog/backlog.csv`.

## Backlog implementacyjny

| ID | Zakres | Warunek odbioru | Status |
|---|---|---|---|
| L2-001 | Operator picker 2–5 obrazów | Różne wymiary lub RGB wywołują poprawny komunikat | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L2-002 | Manualne dodawanie 2–5 obrazów | Test 2/3/5 operandów; brak overflow uint8 | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L2-003 | Dodawanie/mnożenie przez liczbę | Granice 0/255, stała ujemna i 0 obsłużone zgodnie z polityką | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L2-004 | Różnica i różnica bezwzględna | Test ujemnej różnicy i abs, sposób wyświetlania jawny | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L2-005 | NOT/AND/OR/XOR | Zgodność kanałów/wymiarów, testy z 0,127,255 | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L2-006 | Maska 0/1 ↔ 0/255 | Wynik poprawny i odwracalny dla danych binarnych | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L2-007 | Moduł filtracji i 3 polityki brzegów (OpenCV dopuszczone) | Trzy polityki i narożniki przetestowane; dobór maski, borderType i mapowania signed jawny. | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L2-008 | Trzy warianty wygładzania | Macierze wyświetlane, poprawny wynik testu ze slajdów | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L2-009 | 3 maski Laplasjanu | Maski opisane i przetestowane; poprawne przetworzenie signed | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L2-010 | Sobel Gx/Gy | Test gradientu pionowego/poziomego, obrzeża | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L2-011 | 8 kierunkowych masek Kirscha | 8 nazwanych kierunków; test każdej maski; nie Prewitt | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L2-012 | Mediana 3/5/7/9 | Wyniki 4 okien i 3 polityk brzegu, narożniki, stała n, ziarno impulsowe; GUI wybiera opcję. | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L2-013 | Canny (OpenCV dopuszczone) | Dwa progi użytkownika, test znanej krawędzi i parametrów; odnotowane API cv2.Canny. | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L2-014 | Własne obrazy testowe LAB2 | Dane wejścia + expected + porównanie zdjęć | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L2-015 | Odbiór i tag LAB2 | 5 zadań LAB2 przyjętych; regresja LAB1; tag v0.2.0 | NOT_STARTED |

## Gate wydania

- [ ] Każdy wymagany algorytm poprawny na małej macierzy z wynikiem kontrolnym.
- [ ] Wszystkie wymagane parametry da się ustawić w GUI; błędy pokazują komunikaty.
- [ ] Obraz źródłowy i wynik można równocześnie zobaczyć i zapisać.
- [ ] Policy review: zad.1 manualne i bez OpenCV, w zad.2–5 każde wywołanie OpenCV ma odnotowane źródło zgody, parametry i test.
- [ ] Testy jednostkowe, integracyjne, GUI (na środowisku z PySide6) i manualny smoke zakończone.
- [ ] Zrzuty ekranu, własne dane testowe i komentarze do algorytmów dołączone.
- [ ] Changelog, commit i tag wydania.
