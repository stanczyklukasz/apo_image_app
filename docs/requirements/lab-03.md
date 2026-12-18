# LAB3 — kanoniczna specyfikacja na podstawie PDF

Źródło: `docs/Lab3_APOZ2026_2027.pdf`; punktacja: **8 pkt**. To jest **wymaganie**, nie raport implementacji.

## Zakres i kryteria odbioru

### Z1, 1 pkt

Przekształcenie zakresu jasności p1–p2 na q3–q4 wskazane przez użytkownika.

### Z2, 4 pkt

Segmentacja: dwa progi użytkownika, Otsu, adaptacyjne, GraphCut.

### Z3, 2 pkt

Morfologia: erozja, dylacja, otwarcie, zamknięcie; elementy 5×5 krzyż i prostokąt.

### Z4, 1 pkt

Szkieletyzacja obiektu na masce binarnej.

## Backlog implementacyjny

| ID | Zakres | Warunek odbioru | Status |
|---|---|---|---|
| L3-001 | Przekształcenie p1-p2 → q3-q4 | Cztery granice, walidacja, histogramy źródła i wyniku, zapis | ACCEPTED |
| L3-002 | Progowanie w dwóch progach | Test t1-1/t1/t2/t2+1, walidacja t1<=t2, histogram i zapis maski | ACCEPTED |
| L3-003 | Otsu | Test bimodalny, stały i remis progów, próg w nazwie wyniku i zapis maski | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L3-004 | Adaptacyjne progowanie | Średnia i Gauss, nieparzyste okno, parametr C, polaryzacja, maska PNG, test nierównego oświetlenia | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L3-005 | Specyfikacja segmentacji grafowej | Wariant, wejście, znaczniki, wynik i ograniczenia ustalone w DEC-06 | NOT_STARTED |
| L3-006 | Algorytm wybrany w DEC-06 | Poprawny przekrój dla klasycznego GraphCut albo poprawna segmentacja przez `cv2.grabCut` w dopuszczonym wariancie | NOT_STARTED |
| L3-007 | GraphCut GUI/ROI/seed + wynik | Poprawna segmentacja na minimum 2 obrazach, praca w tle, braki seed walidowane | NOT_STARTED |
| L3-008 | Maski krzyż i prostokąt 5×5 | 5×5, punkt centralny, podgląd maski | ACCEPTED |
| L3-009 | Erozja i dylacja | Test figury przy brzegu, test elementu strukturalnego | ACCEPTED |
| L3-010 | Otwarcie i zamknięcie | Test wyspy i dziury, wejściowy obraz niezmieniony | ACCEPTED |
| L3-011 | Szkieletyzacja | Test linii, prostokąta i rozwidlenia; kończy się | NOT_STARTED |
| L3-012 | Obrazy testowe LAB3 | Dane i wyniki demonstracyjne + parametry, opis ograniczeń | NOT_STARTED |
| L3-013 | Odbiór i tag LAB3 | Wszystkie 4 zadania LAB3; regresja LAB1/2; tag v0.3.0 | NOT_STARTED |

## Gate wydania

Zadanie 3 zostało zaimplementowane na jawne polecenie użytkownika przed formalnym
odbiorem LAB2. Morfologia używa OpenCV. Zakres stosowania biblioteki i plan
pozostałych zmian są w [DEC-10](../decisions/decision-log.md)
i [backlogu](../../backlog/opencv-refactor.md). Menu `Lab 3 / Morfologia…` otwiera modalny
dialog. Użytkownik potwierdził akceptację zadania 3 przez prowadzącą.
Kontrakt, odbiór i scenariusze regresji opisuje [dokumentacja morfologii](../LAB3_MORFOLOGIA.md).

- [ ] Każdy wymagany algorytm poprawny na małej macierzy z wynikiem kontrolnym.
- [ ] Wszystkie wymagane parametry da się ustawić w GUI; błędy pokazują komunikaty.
- [ ] Obraz źródłowy i wynik można równocześnie zobaczyć i zapisać.
- [ ] Policy review: brak zakazanych procedur i magicznych wywołań w kodzie produkcyjnym.
- [ ] Testy jednostkowe, integracyjne, GUI (na środowisku z PySide6) i manualny smoke zakończone.
- [ ] Zrzuty ekranu, własne dane testowe i komentarze do algorytmów dołączone.
- [ ] Changelog, commit i tag wydania.
