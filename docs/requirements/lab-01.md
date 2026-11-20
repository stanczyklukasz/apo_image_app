# LAB1 — kanoniczna specyfikacja na podstawie PDF

Źródło: `docs/LAB1_APOZ2026_2027.pdf`; punktacja: **11 pkt**. To jest **wymaganie**, nie raport implementacji.

## Zakres i kryteria odbioru

### Z1, 3 pkt

BMP/TIF/PNG/JPG, otwieranie, zapis, duplikowanie, jednoczesny widok wielu obrazów/operandów/wyniku; fit, pełny ekran, 1:1.

### Z2, 1,5 pkt

Ręczne tworzenie tablicy histogram/LUT dla szarości i koloru, jej prezentacja, **edycja**, wydajne przewijanie całej tabeli. DEC-01: edycja roboczej kopii liczników jest obligatoryjna; mapa przekodowań jasności `p→q` to drugi, dodatkowy widok (nie jest warunkiem PDF).

### Z3, 2,5 pkt

Histogram słupkowy rysowany przez własne normowanie wysokości; statystyki; bez automatycznych procedur wykresów słupkowych.

### Z4, 2 pkt

Liniowe rozciąganie i selektywna equalizacja histogramu z obrazami wynikowymi, bez procedur OpenCV.

### Z5, 2 pkt

Negacja, redukcja poziomów szarości/rekantyzacja, próg binarny i odwrotny z zachowaniem szarości; progi w kontekście histogramu, bez OpenCV; własne obrazy dwumodalne/zawężone/pełen zakres. Zatwierdzona definicja projektowa progu odwrotnego: `p<=t → p`, `p>t → 0` (DEC-02).

## Backlog implementacyjny

| ID | Zakres | Warunek odbioru | Status |
|---|---|---|---|
| L1-001 | Baseline repo i testy | Zapisany raport z wynikami; baseline + lista błędów GUI; brak deklaracji nieuruchomionych testów. | PARTIAL |
| L1-002 | Usuń print z histogramu i popraw menu | Brak logów pikseli; odpowiedni test histogramu przechodzi; menu dokumentowane zgodnie z rzeczywistością. | PARTIAL |
| L1-003 | Szkielet dark theme + menu | Menu działa z klawiatury; ciemny motyw czytelny przy HiDPI; brak pustych aktywnych poleceń. | PARTIAL |
| L1-004 | Lista dokumentów i aktywny kontekst | Aktywny dokument zawsze jasny; wybór aktualizuje menu i histogram; zamknięcie bez usuwania pozostałych. | PARTIAL |
| L1-005 | ImageCanvas fit/zoom/1:1 | Fit bez kadrowania; 1:1, fullscreen przez L1-006, 73%; Ctrl+wheel zoom, wheel scroll; test 3 rozmiarów. | PARTIAL |
| L1-006 | Pełnoekranowy podgląd | F11/akcja otwiera pełny ekran aktywnego; Esc przywraca stan/zoom. | PARTIAL |
| L1-007 | Równoczesny podgląd wielu obrazów — minimum PDF | Obraz źródłowy i wynik widać jednocześnie; można ułożyć okna obok siebie; aktywny dokument jednoznaczny; zamknięcie jednego nie usuwa pozostałych. | PARTIAL |
| L1-008 | Regresja otwórz/zapisz/duplikuj | BMP/TIF/PNG/JPG odczyt i zapis w dozwolonych kanałach; kopia niezależna; anulowanie nie zmienia stanu. | PARTIAL |
| L1-009 | Ręczne liczniki szarości/RGB | 256 liczników/kanał; suma N; testy obrazów stałych i R/G/B; zakaz bibliotecznego histogramu. | PARTIAL |
| L1-010 | Statystyki histogramu | Testy na małych macierzach z oczekiwanym wynikiem; kanał aktualizuje statystyki. | PARTIAL |
| L1-011 | Ręczny wykres QPainter | Żadnej procedury plot bars; słupki rysowane w pętli; resize, max=0, 256 poziomów; screenshot test. | PARTIAL |
| L1-012 | Histogram w kontekście dokumentu | Zmiana aktywnego obrazu aktualizuje wykres i nazwy kanałów; operacje nie chowają histogramu. | PARTIAL |
| L1-013 | QAbstractTableModel i przewijanie | QAbstractTableModel, 256 poziomów × kanały, przewijanie, sprawne odczyty, podpisy kanałów; źródłowy histogram read-only. | PARTIAL |
| L1-014 | Edycja tablicy LUT | Akceptowane tylko integer >= 0, reset/recalc, odświeżenie QPainter, czytelny napis dane robocze i brak mutacji obrazu. | PARTIAL |
| L1-015 | Kontrola okienkowa 1/10/50 | Przejście przez wszystkie 256 poziomów; zawsze widoczna bieżąca pozycja. | PARTIAL |
| L1-016 | Ręczne rozciąganie histogramu | Zero OpenCV, test zawężonego zakresu i stałego obrazu, nie modyfikuje źródła. | PARTIAL |
| L1-017 | Ręczna equalizacja selektywna | Ręczne liczniki, CDF, cdf_min; test 4x5 z W1; zero OpenCV. | PARTIAL |
| L1-018 | Negacja | Test [0,127,255], wynik nowy i niezmienione źródło. | PARTIAL |
| L1-019 | Powtórna kwantyzacja | 2..256, test granic/num_levels, wynik ma nie więcej niż żądaną liczbę poziomów. | PARTIAL |
| L1-020 | Progowanie binarne z histogramem | Histogram widoczny i oznaczony próg, poprawna granica, wynik osobny. | PARTIAL |
| L1-021 | Progowanie odwrotne z zachowaniem szarości | Na pikselach t-1,t,t+1 wynik zgodny z DEC-02, widoczna linia progu, nowe dokumenty, bez cv2. | PARTIAL |
| L1-022 | Własne obrazy testowe LAB1 | 3 własne przypadki + opisy histogramów + oczekiwane zachowanie dla algorytmów. | PARTIAL |
| L1-023 | OperationService i rejestr operacji | Oryginał bez zmian, walidacja, nowe UUID i nazwy, test integracyjny. | PARTIAL |
| L1-024 | QThread worker i obsługa błędów | GUI reaguje na kliknięcia, worker kończy się bez orphan; cancel nie zostawia wyniku. | PARTIAL |
| L1-026 | Dodatkowa LUT mapowania jasności p→q | Mapa 0..255, walidacja, nowy wynik, niezmienione źródło, możliwość resetu; oddzielony od roboczego histogramu. | PARTIAL |
| UX-001 | Układanie i synchronizacja niezależnych okien obrazu (EXTRA) | Dwa wybrane ImageWindow obok siebie, 3+ w układzie siatki na pulpicie; włącz/wyłącz link zoom/pan, bez zmiany obrazu i bez QSplitter. | PARTIAL |
| L1-025 | Odbiór i tag LAB1 | Lista LAB1 podpisana ACCEPTED; sprawdzone GUI na Windows; tag v0.1.0. | NOT_STARTED |

## Decyzja projektowa o GUI — nie dodatkowy wymóg PDF

`UX-02`: docelowo mały launcher + osobne top-level okna obrazów + modeless okna narzędzi (`GUI-000..004`, `UX-001`). Gate LAB1 z1 wymaga **widocznych jednocześnie** obrazów i trzech trybów wyświetlania; może go tymczasowo spełnić istniejące MDI. Docelowa migracja nie zwalnia z żadnego zadania LAB1. `O programie` pozostaje nienaruszalne (ABOUT-01).

## Gate wydania

- [ ] Każdy wymagany algorytm poprawny na małej macierzy z wynikiem kontrolnym.
- [ ] Wszystkie wymagane parametry da się ustawić w GUI; błędy pokazują komunikaty.
- [ ] Obraz źródłowy i wynik można równocześnie zobaczyć i zapisać.
- [ ] Policy review: brak zakazanych procedur i magicznych wywołań w kodzie produkcyjnym.
- [ ] Testy jednostkowe, integracyjne, GUI (na środowisku z PySide6) i manualny smoke zakończone.
- [ ] Zrzuty ekranu, własne dane testowe i komentarze do algorytmów dołączone.
- [ ] Changelog, commit i tag wydania.
- [ ] Dla LAB1 z2: przewijanie tabeli z krokami 1/10/50 i jasne rozróżnienie liczników źródłowych / roboczych.
- [ ] Dla LAB1 z5: sprawdzone p=t, p=t-1 i p=t+1 dla progowania odwrotnego.

## Checkpoint źródłowy LAB1_NATIVE

Założenia są zaimplementowane w kodzie, ale GUI pozostaje **NOT_RUN** z powodu braku PySide6 na aktualnym systemie. Oznaczenie `PARTIAL` oznacza wykonanie kodu i oczekiwanie na gate Windows; **nie jest równoznaczne z zaliczeniem LAB1**. Zobacz `IMPLEMENTATION_CHECKPOINT_LAB1_NATIVE.md`.
