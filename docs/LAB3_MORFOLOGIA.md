# Lab 3 - zadanie 3: morfologia

Źródło: `docs/Lab3_APOZ2026_2027.pdf`, zadanie 3 (2 pkt).
Zakres: erozja, dylacja, otwarcie i zamknięcie, elementy 5x5: krzyż i prostokąt.
Pozostałe zadania LAB3 nie są częścią tej implementacji.

## Korzystanie

1. Otwórz obraz w skali szarości lub maskę binarną.
2. W jego oknie wybierz **Segmentacja → Morfologia…** (w układzie LAB wybierz **LAB 3 → Morfologia…**).
3. Wybierz operację i element strukturalny. Macierz pokazuje aktywne pola jako 1;
   środek znajduje się w wierszu 3, kolumnie 3 (indeksy 2, 2).
4. Kliknij `Wykonaj - nowy obraz`. Dialog zamknie się, obliczenia wykonają się
   w tle, a wynik pojawi się w osobnym oknie. Źródło pozostanie niezmienione.

Dialog jest modalny względem okna źródłowego, zgodnie z jawną prośbą użytkownika.
Inne okna obrazów pozostają niezależne. `Zamknij`, Esc lub krzyżyk anulują dialog
bez uruchamiania operacji. Menu jest wyłączone dla RGB/RGBA.

## Algorytm i kontrakt

- Niepusta dwuwymiarowa tablica NumPy `uint8`; wynik ma ten sam kształt i dtype.
- Obsługiwane są szarości 0..255 oraz maski 0/1 i 0/255. Kodowanie maski jest
  zachowane; nie następuje niejawne progowanie ani konwersja koloru.
- Erozja: minimum po aktywnych sąsiadach przez `cv2.erode`.
  Dylacja: maksimum przez `cv2.dilate`.
- Otwarcie: erozja, następnie dylacja. Zamknięcie: dylacja, następnie erozja.
- Zawsze ten sam wycentrowany element 5x5 w obu etapach operacji złożonej.
- Sąsiedzi poza obrazem są pomijani. Jest to neutralne uzupełnienie:
  255 dla erozji i 0 dla dylacji. Ta reguła i obsługa szarości są przyjętymi
  decyzjami implementacji; PDF nie określa tych szczegółów.
- Na jawne polecenie użytkownika implementacja korzysta z OpenCV.
  `cv2.getStructuringElement` buduje `MORPH_CROSS` lub `MORPH_RECT`, rozmiar (5, 5),
  anchor (2, 2). Erozja/dylacja mają `iterations=1`, `BORDER_CONSTANT` i odpowiednio
  `borderValue=255` lub `0`, dzięki czemu zachowują wcześniejszą regułę brzegów.
  Otwarcie/zamknięcie składają te operacje z właściwym neutralnym brzegiem każdego etapu.
  Wyjątek jest decyzją użytkownika zapisaną w `docs/decisions/decision-log.md`,
  nie ogólną zgodą z PDF dla LAB3. Walidacja i prezentacja pozostają własne.

Kod: `algorithms/morphology.py`, `application/morphology.py`, `ui/lab3_window.py`.
Dokumenty i wyniki obsługuje istniejący `OperationService`, a okna i worker:
`WindowManager`. Wynik ma nazwę źródła, operację i nazwę elementu.

## Weryfikacja

Testy: `app/tests/unit/algorithms/test_morphology.py`, `app/tests/test_lab3_ui.py`
oraz rozszerzony `app/tests/test_manual_policy.py`. Małe wzorce kontrolne, brzegi,
walidacja, niezależność danych i porównanie wszystkich operacji z niezależnym,
ręcznym wzorcem pikselowym w testach. Integracja sprawdza modalność, podgląd elementu,
przypisanie do źródła i cykl życia okien.

**Odbiór zadania 3.** Użytkownik potwierdził akceptację prowadzącej.
Tickety `L3-008`–`L3-010` mają status `ACCEPTED`. Potwierdzenie dotyczy
istniejącej morfologii. Poniższe wyniki testów pochodzą z wcześniejszych
sprawdzeń implementacji.

Wyniki pierwotnej ręcznej implementacji (2026-11-21): pełny pytest **169 PASS**, Windows / Qt offscreen.
Nowe moduły i testy: Ruff i format PASS. Kontrole całego repozytorium nadal
FAIL z problemami istniejącymi przed zmianą: Ruff 90, format 26 plików,
Pyright 27 błędów. Test tytułu i treści `O programie` PASS.

Po zmianie na OpenCV: **34 PASS** dla morfologii, GUI LAB3 i polityki algorytmów;
**169 PASS** dla zestawu z pominięciem dwóch istniejących, nieśledzonych plików
`test_lab2_w2_review.py` i `test_lab2_w2_ui_contract_static.py`.
Pełny pytest zatrzymuje się przy kolekcji: `test_lab2_w2_review.py` importuje
nieistniejące `kirsch_filter` z `algorithms.filters`. Tych plików nie zmieniano.
Zmodyfikowane moduł morfologii i jego testy: Ruff i format PASS. Całe repozytorium:
Ruff 91 zgłoszeń, format 29 plików, Pyright 32 błędy (poza zmienianą morfologią).

## Scenariusz regresji na Windows

- Otwórz maskę i zdjęcie szare, wybierz kolejno 4 operacje i 2 elementy.
- Sprawdź obiekt przy brzegu, pojedynczy punkt i otwór; porównaj źródło z wynikiem.
- Przy długiej nazwie źródła sprawdź tooltip, mały rozmiar okna i skalowanie DPI.
- Sprawdź blokadę okna źródłowego i niezależność pozostałych okien.
- Anuluj przyciskiem, Esc i krzyżykiem; otwórz dialog ponownie.
- Uruchom operację, zamknij źródło podczas obliczeń; bez osieroconego narzędzia
  i bez dodawania wyniku do zamkniętego dokumentu.
- Zapisz wynik, sprawdź niezmienione menu LAB2, histogram/LUT i `O programie`.
