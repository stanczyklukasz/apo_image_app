# LAB4 — kanoniczna specyfikacja na podstawie PDF

Źródło: `docs/Lab4_APOZ2026_2027.pdf`; punktacja: **5 pkt**. To jest **wymaganie**, nie raport implementacji.

## Zakres i kryteria odbioru

### Z1, 3 pkt

Momenty, pole, obwód, aspectRatio, extent, solidity, equivalentDiameter; eksport tekstu do Excela; testy znaków graficznych.

### Z2, 2 pkt

Zadanie obejmuje jedną z dwóch funkcji. Do wyboru jest detekcja krawędzi transformatą Hougha albo inpainting.

## Backlog implementacyjny

| ID | Zakres | Warunek odbioru | Status |
|---|---|---|---|
| L4-001 | Wybór obiektu binarnego | Wybór składowej albo całej maski, obie polaryzacje i podświetlenie | ACCEPTED |
| L4-002 | Momenty surowe i centralne | m00/m10/m01 i momenty uzgodnionego rzędu; test prostokąt | ACCEPTED |
| L4-003 | Pole i obwód | Test kwadrat, otwór i komponent stykający się z brzegiem | ACCEPTED |
| L4-004 | 4 współczynniki kształtu | Test porównywalny z obliczeniem ręcznym, brak dzielenia przez zero | ACCEPTED |
| L4-005 | Tekstowy eksport do Excela | Excel odczytuje, wartości i jednostki zgadzają się | ACCEPTED |
| L4-006 | Znaki i figury binarne | Co najmniej wskazane figury i raport testu cech | ACCEPTED |
| L4-007 | Hough lub inpainting według DEC-08 | Detekcja linii poziomej, pionowej i skośnej dla Hougha. Rekonstrukcja ubytku z maski dla inpaintingu. | NOT_STARTED |
| L4-008 | Narzędzie wybranego wariantu | Użytkownik uruchamia operację z okna obrazu, widzi wynik i może go zapisać | NOT_STARTED |
| L4-009 | Odbiór i tag LAB4 | 2 zadania LAB4; komplet testów; tag v0.4.0 | NOT_STARTED |

## Gate wydania

- [ ] Każdy wymagany algorytm poprawny na małej macierzy z wynikiem kontrolnym.
- [ ] Wszystkie wymagane parametry da się ustawić w GUI; błędy pokazują komunikaty.
- [ ] Obraz źródłowy i wynik można równocześnie zobaczyć i zapisać.
- [ ] Policy review: brak zakazanych procedur i magicznych wywołań w kodzie produkcyjnym.
- [ ] Testy jednostkowe, integracyjne, GUI (na środowisku z PySide6) i manualny smoke zakończone.
- [ ] Zrzuty ekranu, własne dane testowe i komentarze do algorytmów dołączone.
- [ ] Changelog, commit i tag wydania.
