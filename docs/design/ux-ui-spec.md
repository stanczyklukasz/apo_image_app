# Specyfikacja UX/UI — APO Studio (desktop PySide6)

Status: docelowy kierunek **zaakceptowany**, nie aktualne GUI. Gate LAB1 wymaga równoczesnych obrazów (L1-007); pełne single/compare/grid i synchronizacja są w EXTRA UX-001, żeby nie opóźnić algorytmów.

## Model pracy

- **Dokument**: dane obrazu (UUID, tablica pikseli, oryginalna ścieżka lub brak, nazwa, typ/dtype, historia pochodzenia).
- **Widok**: sposób pokazania dokumentu. Ten sam dokument może mieć wiele widoków bez kopiowania pikseli.
- **Operacja**: lista operandów i parametrów; uruchomienie tworzy nowy dokument.
- **Aktywny dokument**: zawsze zaznaczony wizualnie. Gdy działa porównanie, wybór aktywnego obrazu nie może być niejawny.

## Układ docelowy

```
┌────────────────────────────────────────────────────────────────────────────┐
│ APO Studio   Plik Edycja Obraz Operacje Filtry Segmentacja Analiza Widok Pomoc│
├────────────────────────────────────────────────────────────────────────────┤
│ Otwórz Zapisz Duplikuj | − 100% + Dopasuj 1:1 Pełny ekran | Tryby widoku │
├──────────────┬───────────────────────────────────────────┬─────────────────┤
│ OTWARTE      │ Pojedynczy | Porównanie | Siatka           │ PARAMETRY       │
│ OBRAZY       │                                           │ operacja/tryb   │
│ miniatury    │ WIDOK OBRAZU / DWA PANELE / SIATKA        │ źródła + opcje  │
│ nazwy, typ   │ pan, zoom, przewijanie                    │ [Podgląd]       │
│ wymiary      │                                           │ [Zastosuj]      │
├──────────────┴───────────────────────────────────────────┴─────────────────┤
│ HISTOGRAM (ręcznie rysowany) | R/G/B | statystyki | tabelaryczny LUT │
├────────────────────────────────────────────────────────────────────────────┤
│ Pasek statusu: obraz, rozmiar, kanały, zoom, pozycja piksela, zadanie   │
└────────────────────────────────────────────────────────────────────────────┘
```

## Tryby dokumentów

1. **Pojedynczy:** zakładki lub lista dokumentów; otwarcie domyślnie w `Fit to viewport` (obraz wykorzystuje dostępną szerokość/wysokość **z zachowaniem proporcji i bez kadrowania**). Przełączenie dokumentu nie niszczy jego stanu zoom/pan.
2. **Porównanie:** dwa panele w `QSplitter`, wybieralne obrazy, domyślnie oryginał/wynik; **widoczny przełącznik synchronizacji Zoom/Pan**. Dla różnych rozmiarów synchronizacja centrum po względnych współrzędnych, a zoom jako spójny poziom wizualny; bez zmiany pikseli.
3. **Siatka:** 2–5 operandów + wynik (LAB1, LAB2), siatka elastyczna. Podpisy nad każdym panelem, osobne zamknięcie widoku bez zamykania dokumentu.
4. **Pełny ekran:** osobny pełnoekranowy widok aktywnego obrazu albo przełączenie centralnego view, `Esc` wraca; jest to dosłowny tryb wymagany LAB1, nie tylko zmaksymalizowanie okna głównego.

## Zoom i dopasowanie

Skróty propozycja: `Ctrl++` (powiększ), `Ctrl+-` (pomniejsz), `Ctrl+0` (fit), `Ctrl+1` (100%), `F11` (pełny ekran), `Esc` (powrót). `Ctrl` to modyfikator Qt (oba fizyczne klawisze Ctrl); użytkownik mówił o lewym Ctrl, ale aplikacja nie będzie używać niestandardowego kodu platformowego bez osobnej decyzji. Użycie samego kółka **nigdy nie zmienia powiększenia**.


| Funkcja | UI | Zachowanie / test |
|---|---|---|
| Dopasuj | przycisk + menu `Widok → Dopasuj do okna` | skala `min(viewport_w / image_w, viewport_h / image_h)`, zachowaj proporcje; bez resamplingu danych |
| Naturalny 1:1 | `Widok → Oryginalny rozmiar (100%)` | 1 piksel obrazu = 1 logiczny piksel widoku, sprawdzić DPR/HiDPI |
| Pełny ekran | `Widok → Pełny ekran`, F11 | obraz na ekranie, `Esc` powrót |
| Powiększ / Pomniejsz | +/- w toolbarze **i skróty Ctrl++ / Ctrl+-**; **Ctrl+koło myszy** | zoom wokół kursora, limit np. 10%–1600% — techniczna propozycja |
| Dowolna skala | edytowalne `QComboBox` lub `QDoubleSpinBox` z `%` | wartość jawna np. 73%, normalizowana, zapis stanu widoku |
| Pan | przeciągnięcie obrazu i przewijanie zwykłym kółkiem | Bez Ctrl kółko tylko przewija; nie powoduje zoomu |
| Automatyczny fit przy otwarciu | domyślnie | obraz dobrze widoczny; tryb 100% nadal jednym kliknięciem |

**Uwaga:** „na całą szerokość” w sensie dosłownego `width-fit` może obciąć wysoki obraz w pionie. Proponowane domyślne zachowanie to `contain/fit`, a dodatkowa akcja `Wypełnij szerokość` może być extra. LAB1 wymaga dopasowania do okna i pełnego ekranu, nie bezwzględnego wypełnienia szerokości.

Technika: `QGraphicsView` + `QGraphicsScene` + `QGraphicsPixmapItem` lub solidnie zaimplementowany własny widget transformacyjny. Stan renderingu nie jest stanem źródłowych pikseli. Nie zapisuj obrazów do plików po każdym zmianie powiększenia.

## Histogram i LUT

- Panel **dokowalny** (`QDockWidget`) albo widoczny panel pod workspace, z możliwością powiększenia. Nie ukrywać jedynego histogramu za wieloma kliknięciami podczas progowania LAB1.
- Histogram aktualnego dokumentu: kanał `Szarości` albo `R/G/B`, nazwany wyraźnie. Opcjonalnie nałożenie wielu kanałów wyłącznie jeśli każdy jest rysowany ręcznie.
- Wykres przez `QPainter`: samodzielna normalizacja słupków. Oś 0–255, max(count), tekstowe statystyki.
- Gdy użytkownik wybiera próg, suwak i pionowy wskaźnik progu pojawiają się **na tym samym histogramie**, z bieżącą wartością i podglądem wynikowym. Próg jest liczbą, nie przybliżeniem pozycji myszy.
- Widok LUT: `QTableView` z `QAbstractTableModel`, 256 poziomów, po kolumnie na kanał; przewijanie, skok do poziomu, skok o 1/10/50 (nawiązanie do W1), kopiowanie. Edycja oznaczona jako odrębny tryb i odrębne dane robocze, nie fałszuje niejawnie histogramu źródłowego.

## Parametry operacji

- Panel po prawej z nazwą algorytmu, krótkim opisem z terminologią laboratoriów, aktualnymi operandami, polami walidowanymi (`QSpinBox`, `QComboBox` itd.).
- Żaden panel nie uruchamia obliczeń przed wprowadzeniem kompletu parametrów.
- `Podgląd` może być opóźniony/debounce, ale pełna operacja na dużym obrazie odbywa się w tle. `Zastosuj` tworzy nowy dokument i przełącza na porównanie.
- Przy LAB2 operacjach 2–5 obrazów pokazać sloty operandów (numer, miniatura, rozmiar), przycisk dodaj/usuń i **walidację** przed wykonaniem.
- W komunikacie błędu pokaż, która para źródeł ma różne wymiary/typ i co poprawić.

## Dark mode

- Domyślny ciemny `QPalette` + ograniczone QSS; kontrast minimum praktycznie WCAG AA dla tekstów, kolor nie jedyny nośnik znaczenia.
- R, G, B muszą pozostać odróżnialne od siatki i tła (legenda, nazwy, kontrast).
- UI skaluje się przy 125/150/200% systemowego DPI, ma focus i tooltipy, jest obsługiwalny klawiaturą.
- Light mode jest **extra** i nie może opóźniać LAB1–4.

## Anti-patterns

- Pływające okno dla każdej operacji bez zarządzania kontekstem.
- Obraz o wysokiej rozdzielczości pokazany na 1:1 w mikroskopijnym oknie bez jasnej akcji `Dopasuj`.
- Zmiana zoom przez `PIL.resize()` i nadpisywanie/eksport obrazu (zoom to transformacja widoku).
- Praca na „ostatnio wczytanym” obrazie bez identyfikatora dokumentu.
- Rysowanie słupków przez `matplotlib.bar`.

## Manualny UX smoke (LAB1 gate)

Otwórz 3 zdjęcia (grayscale, RGB, TIFF), wybierz dwa źródła, duplikuj jedno, zamknij inne, sprawdź aktywny dokument i zapis. Po otwarciu obraz mieści się w widoku; zoom 100%, 50%, 200%; pełny ekran + Esc. Zaznacz próg i równolegle widoczny histogram; utwórz wynik, porównaj go z oryginałem. Żadna akcja nie zmienia oryginału.
