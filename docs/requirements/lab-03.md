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
| L3-001 | Przekształcenie p1-p2 → q3-q4 | Wartości graniczne, walidacja i wykres wej./wyj. | NOT_STARTED |
| L3-002 | Progowanie w dwóch progach | Test t1-1/t1/t2/t2+1 i walidacja t1<=t2 | NOT_STARTED |
| L3-003 | Otsu | Test bimodalny, stały i remis progów | NOT_STARTED |
| L3-004 | Adaptacyjne progowanie | Odd size, parametr C, test nierównego oświetlenia | NOT_STARTED |
| L3-005 | Specyfikacja segmentacji grafowej | Opis grafu, t-links i n-links, wynik i ograniczenia zatwierdzone | NOT_STARTED |
| L3-006 | Ręczny solver min-cut/max-flow | Tiny graph test, poprawność przekroju, brak cv2.grabCut | NOT_STARTED |
| L3-007 | GraphCut GUI/ROI/seed + wynik | Poprawna segmentacja na minimum 2 obrazach, praca w tle, braki seed walidowane | NOT_STARTED |
| L3-008 | Maski krzyż i prostokąt 5×5 | 5×5, punkt centralny, podgląd maski | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L3-009 | Erozja i dylacja | Test figury przy brzegu, test elementu strukturalnego | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L3-010 | Otwarcie i zamknięcie | Test wyspy i dziury, wejściowy obraz niezmieniony | IMPLEMENTED_PENDING_WIN_GUI_QA |
| L3-011 | Szkieletyzacja | Test linii, prostokąta i rozwidlenia; kończy się | NOT_STARTED |
| L3-012 | Obrazy testowe LAB3 | Dane i wyniki demonstracyjne + parametry, opis ograniczeń | NOT_STARTED |
| L3-013 | Odbiór i tag LAB3 | Wszystkie 4 zadania LAB3; regresja LAB1/2; tag v0.3.0 | NOT_STARTED |

## Gate wydania

Zadanie 3 zostało zaimplementowane na jawne polecenie użytkownika przed formalnym
odbiorem LAB2. Na późniejsze jawne polecenie użytkownika morfologia używa OpenCV
(wyjątek zapisany w dzienniku decyzji). Menu `Lab 3 / Morfologia…` otwiera modalny
dialog. Kontrakt, przyjęte szczegóły i smoke: `docs/LAB3_MORFOLOGIA.md`.
Nie oznacza to realizacji pozostałych zadań ani akceptacji wydania LAB3.

- [ ] Każdy wymagany algorytm poprawny na małej macierzy z wynikiem kontrolnym.
- [ ] Wszystkie wymagane parametry da się ustawić w GUI; błędy pokazują komunikaty.
- [ ] Obraz źródłowy i wynik można równocześnie zobaczyć i zapisać.
- [ ] Policy review: brak zakazanych procedur i magicznych wywołań w kodzie produkcyjnym.
- [ ] Testy jednostkowe, integracyjne, GUI (na środowisku z PySide6) i manualny smoke zakończone.
- [ ] Zrzuty ekranu, własne dane testowe i komentarze do algorytmów dołączone.
- [ ] Changelog, commit i tag wydania.
