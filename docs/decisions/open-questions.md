# Pytania otwarte oraz rejestr historyczny (stan 2026-11-20)

**Źródło prawdy dla zamkniętych decyzji:** `docs/decisions/decision-log.md`. Poniższa tabela jest historycznym rejestrem pytań; pozycje zamknięte nie blokują już ticketów.

| ID | Priorytet | Pytanie i kontekst | Propozycja do zatwierdzenia | Blokuje |
|---|---|---|---|---|
| DEC-01 | ZAMKNIĘTY | Co ma oznaczać „edycja tablicy LUT” z LAB1 z2: edycja liczników histogramu, edycja mapy poziomów, czy edycja ma modyfikować obraz? PDF wymaga edycji, ale nie opisuje skutku. | Przyjęte: histogram draft obowiązkowy; mapa jasności dodatkowo, osobny ticket. | brak |
| DEC-02 | ZAMKNIĘTY | Co dokładnie znaczy „progowanie odwrotne z zachowaniem poziomów szarości” (LAB1 z5)? Materiały omawiają kilka interpretacji i nierówność w punkcie progu. | Zatwierdzono jako wariant projektu: `p<=t → p`, `p>t → 0`. | brak |
| DEC-03 | WYSOKI | Jakiej polityki „bez wysycenia” oczekuje LAB2 z1 przy sumie 2–5 i mnożeniu? PDF wymaga wcześniejszego zawężenia operandów, podaje przykład 1–127 dla 2 operandów. | Podział zakresu na N źródeł: ręczna liniowa kompresja tak, aby `sum<=255`; opisać i pokazać nowe poziomy operandów. | L2-002, L2-003 |
| DEC-04 | ŚREDNI | Jak wizualizować ujemną różnicę dwóch obrazów, skoro dokument wynikowy jest `uint8`? | Osobna metryka signed pośrednio; dla obrazu wyświetlanego jawnie przycięcie albo liniowa normalizacja; dla abs difference klasyczne 0–255. | L2-004 |
| DEC-05 | WYSOKI | Które dokładnie trzy maski Laplasjanu z W2 mają być zaimplementowane i jak mapować wyniki ujemne do 8 bitów? | Przepisać trzy macierze z W2 pod okiem prowadzącej, przetestować jawnie; gotowa `cv2.Laplacian` jest dopuszczona w LAB2 zad.3, ale trzy konkretne maski mają być zgodne z W2. | L2-009 |
| DEC-06 | WYSOKI | Czy LAB3 „GraphCut” oznacza algorytm rozcinania grafu z ręcznym s/t min-cut, czy konkretnie iteracyjny **GrabCut** oparty o GMM? W3 omawia GrabCut. | Ręczny graph-cut + interaktywne foreground/background seeds, chyba że prowadząca wymaga dokładnie GrabCut. | L3-005..L3-007 |
| DEC-07 | ŚREDNI | Jakie rzędy momentów, jak mierzyć obwód obiektu i co robić przy kilku rozłącznych symbolach? PDF nie podaje definicji dyskretnego obwodu. | Raw/central moments co najmniej do rzędu 2; komponenty wybieralne, obwód przyjęty i opisany, `solidity` z wypukłej otoczki. | L4-002..L4-004 |
| DEC-08 | NISKI | Czy wybór Hougha zamiast inpaintingu z LAB4 z2 jest zatwierdzony? | Hough — łatwo pokazać ręczny akumulator, linie i parametry. | L4-007 |
| DEC-09 | ZAMKNIĘTY (OS/termin) | Na jakim systemie ma działać wersja wykonywalna z LAB6 i jaki jest termin każdego oddania? | Windows 11 x64 zatwierdzony; deadline LAB1/LAB2 2026-11-20 23:00. Test pakowania pozostaje. | brak (OS/termin) |
| DEC-10 | ZAMKNIĘTY | Czy wolno formalnie używać gotowego `cv2.Canny`/`cv2.grabCut` tam, gdzie wykład pokazuje OpenCV? | LAB2 z2–5 OpenCV dozwolone na podstawie PDF; LAB1 i LAB2 z1 manualne. LAB3–4 weryfikować zadanie po zadaniu. | brak |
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
- Zakaz skrótów dla LAB1 i LAB2 z1; w LAB2 z2–5 wolno stosować OpenCV zgodnie z instrukcją, z jawnie udokumentowanym API.
- Wydanie każdego LAB jest twardą bramą przed następnym.

## Jak odpowiadać

Pytania DEC-01, DEC-02, DEC-09, DEC-10 i DEC-11 są zamknięte. Pozostałe wymagają odpowiedzi przed implementacją funkcji zależnej. Wszelkie uzgodnienia przenieść do ADR i testów zanim powstanie algorytm.
