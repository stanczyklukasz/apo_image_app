# Pytania otwarte oraz rejestr historyczny (stan 2026-11-20)

**Źródło prawdy dla zamkniętych decyzji:** `docs/decisions/decision-log.md`. Poniższa tabela jest historycznym rejestrem pytań; pozycje zamknięte nie blokują już ticketów.

| ID | Priorytet | Pytanie i kontekst | Propozycja do zatwierdzenia | Blokuje |
|---|---|---|---|---|
| DEC-01 | ZAMKNIĘTY | Co ma oznaczać „edycja tablicy LUT” z LAB1 z2: edycja liczników histogramu, edycja mapy poziomów, czy edycja ma modyfikować obraz? PDF wymaga edycji, ale nie opisuje skutku. | Przyjęte: histogram draft obowiązkowy; mapa jasności dodatkowo, osobny ticket. | brak |
| DEC-02 | ZAMKNIĘTY | Co dokładnie znaczy „progowanie odwrotne z zachowaniem poziomów szarości” (LAB1 z5)? Materiały omawiają kilka interpretacji i nierówność w punkcie progu. | Zatwierdzono jako wariant projektu: `p<=t → p`, `p>t → 0`. | brak |
| DEC-03 | WYSOKI | Jakiej polityki „bez wysycenia” oczekuje LAB2 z1 przy sumie 2–5 i mnożeniu? PDF wymaga wcześniejszego zawężenia operandów, podaje przykład 1–127 dla 2 operandów. | Podział zakresu na N źródeł: ręczna liniowa kompresja tak, aby `sum<=255`; opisać i pokazać nowe poziomy operandów. | L2-002, L2-003 |
| DEC-04 | ZAMKNIĘTY | Jak wizualizować ujemną różnicę dwóch obrazów w `uint8`? | Stałe mapowanie znaku z zerem na poziomie 128. Dostępne również przycięcie do 0 oraz różnica bezwzględna. | brak |
| DEC-05 | ZAMKNIĘTY | Które maski Laplasjanu i jak uwzględnić znak? | Podstawowy, jedynkowy i Laplasjan-Gauss 5×5 z W2. Odpowiedź ze znakiem dodajemy do wejścia przed ograniczeniem wyniku. | brak |
| DEC-06 | ZAMKNIĘTY | Czy LAB3 „GraphCut” dopuszcza GrabCut pokazany we W3? | Projekt stosuje `cv2.grabCut` z prostokątem i maską poprawek. | brak |
| DEC-07 | ZAMKNIĘTY | Jakie rzędy momentów i jaką konwencję obwodu przyjąć? PDF pozostawia wybór definicji pomiaru. | Momenty zwykłe, centralne i znormalizowane do rzędu 3. Pole jako liczba pikseli, obwód po ich odsłoniętych bokach i wypukła otoczka ich kwadratów. Wybór pojedynczej składowej lub całej maski. | brak |
| DEC-08 | ZAMKNIĘTY | Czy wybór Hougha w LAB4 zad. 2 jest zatwierdzony? | Użytkownik wybrał Hougha. Jedna akcja przygotowuje Canny, przyjmuje próg głosów i pokazuje proste. | brak |
| DEC-09 | ZAMKNIĘTY (OS/termin) | Na jakim systemie ma działać wersja wykonywalna z LAB6 i jaki jest termin każdego oddania? | Windows 11 x64 zatwierdzony; deadline LAB1/LAB2 2026-11-20 23:00. Test pakowania pozostaje. | brak (OS/termin) |
| DEC-10 | ZAMKNIĘTY | Od którego zadania wolno stosować gotowe funkcje OpenCV? | LAB2 z2–5, LAB3 i LAB4. LAB1 i LAB2 z1 są ręczne. | brak |
| DEC-11 | ZAMKNIĘTY | Czy ma być opcja Light Mode, czy dark-only do LAB6? | Dark-only do zamknięcia LAB4/5, temat light jako backlog bonusowy. | brak |

## Rozstrzygnięte decyzje o GUI (nie są pytaniami otwartymi)

- `UX-02`: launcher + natywne, niezależne okna obrazów + niemodalne okna narzędzi + `WindowManager`. Dotychczasowy `QMdiArea` tylko jako przejściowy sposób spełnienia wymagań PDF.
- `ABOUT-01`: dialog „O programie” nienaruszalny (tytuł i zawartość), kontrakt w `docs/engineering/about-dialog-immutable.md`.
- `UX-001` nie oznacza już QSplitter ani zakładek; oznacza układanie i synchronizowanie **systemowych okien**.

## Decyzje już przyjęte w rozmowie

- `feat_apo1` jako baza; POC daje komponent histogramu/model i ideę canvas, nie pełną architekturę.
- Domyślny dark mode; light mode tylko opcjonalnie.
- 16-bit nie jest obowiązkowym zakresem, zatem nie implementować.
- Wykres ręczny jest wymogiem krytycznym.
- LAB1 i LAB2 z1 są ręczne. LAB2 z2–5, LAB3 i LAB4 dopuszczają OpenCV z udokumentowanym API.
- Wydanie każdego LAB jest twardą bramą przed następnym.

## Jak odpowiadać

Pytania DEC-01, DEC-02 i DEC-04–DEC-11 są zamknięte. Pozostałe wymagają odpowiedzi przed implementacją funkcji zależnej. Wszelkie uzgodnienia przenieść do ADR i testów zanim powstanie algorytm.
