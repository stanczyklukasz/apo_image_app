# Specyfikacja UX/UI — APO Studio (PySide6, niezależne okna systemowe)

**Status:** bieżący interfejs korzysta z niezależnych okien. Nazwy akcji opisuje [mapa menu](../README.md#mapa-menu-okna-obrazu), a decyzję o układzie okien opisuje [ADR-0005](../architecture/adr/0005-launcher-native-windows.md).

## Założenia nadrzędne

- Prosty **wielookienkowy interfejs desktopowy**: mały **LauncherWindow** + niezależne **ImageWindow** + niemodalne **ToolWindow**.
- Każdy dokument ma własne **systemowe okno obrazu**, które Windows może przesuwać, skalować, minimalizować, maksymalizować i układać na monitorach.
- Narzędzia (histogram, LUT, parametry filtracji) to osobne **okna systemowe**; nie wymagamy zakładek/docków w jednym dużym oknie. Małe, krótkotrwałe dialogi wyboru/zapisu/komunikatów mogą być modalne.
- GUI minimalistyczne, na standardowych widgetach Qt; **dark mode domyślny**, light mode ewentualnie później. Czytelność i spójność ważniejsze niż efektowność.
- **PDF LAB1–6 > ustalenia GUI.** Podział na okna to nasza decyzja projektowa, a nie narzucony przez prowadzącą typ widgetu.
- **NIE WOLNO zmieniać treści ani tytułu dialogu „O programie”.** Kontrakt i skrót SHA-256: `docs/engineering/about-dialog-immutable.md`.

## Schemat okien

```text
[LauncherWindow — małe okno, lista otwartych obrazów]
    |   Plik / Obrazy / Okna / Pomoc / O programie
    |   Otwórz / aktywuj / duplikuj / zapisz / zamknij / zakończ
    |
    +-- [ImageWindow: oryginal.png] -- [ToolWindow: Histogram oryginal.png]
    |             |                      [ToolWindow: LUT oryginal.png]
    |             +--- Widok: Fit / 100% / ± / 73% / Fullscreen
    |
    +-- [ImageWindow: wynik_01.png] -- [ToolWindow: Parametry operacji]
    |
    +-- [ImageWindow: maska.png]
          
WindowManager: rejestr okien i kontekstów, aktywacja, układanie, cleanup
WorkspaceService: jedyne źródło prawdy o dokumentach/pikselach
```

**Przypomnienie:** to osobne **top-level windows**, a nie `QMdiSubWindow` wewnątrz jednego okna.

## Launcher (mały panel sterowania)

- Otwieranie wielu obrazów (także Ctrl+O); lista otwartych dokumentów: nazwa, rodzaj/kanały, rozmiar, opcjonalna mała miniatura.
- Launcher pokazuje tylko przycisk **Otwórz obrazy…**, listę dokumentów i menu `Plik / Okna / O programie`. **Dwuklik** na dokumencie aktywuje jego okno. Bez przycisków Duplikuj/Zapisz/Zamknij/Histogram/LUT/Operacje i bez tekstów instruktażowych. Zapis, duplikacja i operacje są w oknach obrazów.
- Menu **Okna**: `Aktywuj wybrany obraz`, `Ułóż obok siebie / siatka`, `Ułóż kaskadowo`, `Synchronizuj powiększenie i przesuwanie` (checkable), `Zamknij wszystkie obrazy`. Rozmieszczanie w granicach `availableGeometry()` monitora; nie uruchamiać automatycznego przestawiania bez żądania użytkownika.
- W launcherze **nie uruchamiamy** operacji przetwarzania; do tego służy menu okna obrazu związane z jego `document_id`. Brak niejawnego „ostatniego załadowanego” obrazu.
- Kliknięcie **X** przy otwartych dokumentach powoduje zapytanie o zamknięcie całej aplikacji; anulowanie pozostawia wszystkie okna. Zamknięcie przez `Zakończ` działa analogicznie. Szczegóły obsługi niezapisanych zmian dopasować do istniejącego modelu dokumentu.
- Po minimalizacji launchera okna obrazów i narzędzi nadal działają.

## Okno obrazu (ImageWindow)

- **Jeden obraz na osobne systemowe okno** (domyślnie jedno okno na jeden `document_id`, bez kopiowania pikseli). Obraz wynikowy operacji pojawia się jako nowe okno i pozostawia źródło nietknięte.
- Każde okno ma **standardową belkę Windows**, pasek menu, zoom i status. **Widok → Układ menu** pozwala przełączać domyślne kategorie funkcjonalne i grupy `LAB 1`–`LAB 4`. Wybór obowiązuje we wszystkich oknach obrazów i jest zapamiętywany. Histogram z progowaniem i LUT są w **Analizie**. Polecenia przekształcania otwierają narzędzie z wybraną operacją.
- Akcje okna są związane z **jego** `document_id` (również po zmianie focusu), nie z arbitralnym aktywnym oknem aplikacji.
- `ImageCanvas` na `QGraphicsView`: centrowanie, pan, skalowanie **widoku**, bez modyfikacji źródłowego `numpy.ndarray`.
- Po otwarciu obraz domyślnie w trybie **Fit to window** (cały obraz, bez przycięcia, z zachowaniem proporcji); rozmiar okna sensownie ograniczony do ekranu, nie wymuszamy maksimilizacji.
- Zamknięcie okna obrazu powoduje kontrolowany cleanup powiązanych narzędzi. Samo zamknięcie histogramu/LUT nie zamyka obrazu. Operacje niezakończone wymagają bezpiecznej polityki anulowania/oczekiwania.

### Widoki i zoom

| Akcja | Oczekiwane zachowanie | Status |
|---|---|---|
| Dopasuj do okna (`Ctrl+0`) | `min(available_w/image_w, available_h/image_h)` z zachowaniem proporcji, bez crop | LAB1 MUST |
| Oryginalna skala 100% (`Ctrl+1`) | Jeden piksel obrazu do logicznego piksela widoku; test HiDPI | LAB1 MUST |
| Pełny ekran (`F11`, powrót `Esc`) | **Wybrane okno obrazu** zajmuje cały ekran; można wrócić do jego poprzedniej geometrii | LAB1 MUST |
| Przyciski `+`/`−` i `Ctrl++`/`Ctrl+-` | Zoom nie nadpisuje obrazu; skróty widoczne w menu | extra zaakceptowane |
| Pole skali, np. 73% | Edytowalne `QDoubleSpinBox` / `QComboBox`, walidacja | extra zaakceptowane |
| `Ctrl` + kółko | Zoom wokół kursora; standardowy `Qt.ControlModifier` dla obu fizycznych Ctrl | extra zaakceptowane |
| Samo kółko | Przewijanie, **nie zoom** | extra zaakceptowane |
| Pan | Standardowe scrollbary i/lub przeciąganie | extra zaakceptowane |

Przykładowy zakres skal 10–1600% podlega sprawdzeniu ergonomii; nie stanowi wymogu PDF. „Dopasuj” oznacza **zmieść cały obraz**, nie bezwarunkowo rozciągnij na całą szerokość.

## Porównanie i układ okien — bez centralnego splittera

- **Równoczesne widoczne obrazy** są obowiązkowe dla LAB1; realizujemy to przez osobne okna, a w fazie przejściowej może służyć obecne MDI, o ile spełnia PDF.
- **Porównanie** = wybór dwóch okien źródło/wynik i `Okna → Obok siebie`; **siatka** = układ 3–6 niezależnych okien, nie `QSplitter` ani `QTabWidget`.
- Opcjonalne **synchronizowanie Zoom/Pan** łączy aktualnie otwarte obrazy. Przełącznik znajduje się w menu launchera `Okna`, nie w panelu jego zawartości; domyślnie wyłączony. Dla różnych rozmiarów obrazu używamy względnych współrzędnych centrum; nie synchronizujemy źródłowych pikseli.
- Wiele operandów (LAB2 2–5): wybór przez `OperationWindow` z listy dokumentów, z wymiarami i typem; można jednocześnie oglądać wszystkie operandowe okna i wynik.
- Nie należy wprowadzać systemowego snap/tiling jako obowiązkowego warunku: ręczne przestawianie okien zawsze działa, układanie i link zoom to udogodnienia.

## Okna narzędzi i histogramu

- Histogramy i statystyki w **niezależnych niemodalnych oknach**, widoczne jednocześnie z obrazem. **Szarości:** dotychczasowy histogram z progowaniem BEZ ZMIAN. **RGB:** osobne okna R, G, B. **RGBA:** osobne okna R, G, B, A. Każde okno ma statystyki tego kanału i ręcznie malowane 256 słupków przez `QPainter`, z własnym normowaniem. Bez automatycznych generatorów.
- Narzędzie histogramu zachowuje **jawne powiązanie z `document_id`**, nie zamienia danych po kliknięciu innego obrazu; użytkownik może mieć dwa histogramy dwóch obrazów naraz. Dla wygody można dać przełącznik obrazu, lecz jego wartość ma być widoczna.
- **Nie zmieniamy okna LUT:** edytowalna tabela histogramu (`QAbstractTableModel` + `QTableView`) ze skokami 1/10/50 i walidacją liczników; oddzielna LUT mapowania poziomów (`p→q`) jako extra. LUT obrazu RGBA nadal ma liczniki R/G/B; tylko niezależny **histogram kanału alfa** liczy A. Robocze liczniki nie zmieniają oryginalnego obrazu.
- W LAB1 z5 histogram **musi pozostać widoczny przy ustawianiu progu**. Preferowana forma: jedno niemodalne `ThresholdToolWindow` zawiera ręczny histogram, linię progu, pole numeryczne i podgląd/akcję wyniku; alternatywnie dwa równocześnie widoczne, powiązane okna.
- Parametry operacji w małych **niezależnych ToolWindow** z jednoznacznym kontekstem obrazu, `QSpinBox`, `QComboBox`, `QCheckBox`, czytelnymi przyciskami `Zastosuj`/`Zamknij`. Nie tworzyć osobnego okna dla każdej pojedynczej wartości.
- Dłuższe operacje w `QThread`/workerze, GUI pozostaje responsywne; obliczenie tworzy nowy dokument dopiero po sukcesie.

## Model systemu i cykl życia

- `WindowManager` w warstwie UI utrzymuje **silne referencje** do top-level window, pilnuje mapowania `document_id -> ImageWindow/ToolWindow`, posiada API: `open`, `activate`, `close`, `arrange`, `link/unlink`.
- `WorkspaceService` posiada **dokumenty i ich stan**, `WindowManager` wyłącznie **instancje widoków/pozycje okien**, a `OperationService` wykonuje operacje; nie dublować kolekcji pikseli w trzech miejscach.
- `QApplication` ma jedno źródło kontroli zamykania i nie powinno samoczynnie wygaszać aplikacji przy zamknięciu ostatniego obrazu, jeśli launcher nadal istnieje.
- Stan zaznaczenia w launcherze, focus okna obrazu i docelowy `document_id` narzędzia są rozdzielone. Przy każdej akcji użytkownik wie, na jakim obrazie działa.
- Nie pozwalać na osierocone `QThread`, wiszące `QWidget`, podwójny zapis wyniku ani crash po zamknięciu rodzica okna.

## Wygląd i jakość

- Standardowe Qt widgets (`QMainWindow`, `QWidget`, `QToolBar`, `QListView`, `QDialog`, `QScrollBar`, `QStatusBar`) z czytelnym dark `QPalette` i ograniczonym QSS.
- Jednolite marginesy, focus ring, tooltipy, kontrast tekstu, obsługa skrótów, skalowanie 125/150/200% Windows.
- Pamiętać, że natywna belka tytułu jest częścią Windows; jej kolor zależy częściowo od motywu systemowego.
- **Nie narzucać** własnych, ozdobnych frameless windows, WebView, frameworków CSS, menedżerów layoutu ani nowej zależności UI bez potrzeby.
- Light mode i zaawansowane zapisywanie rozkładu okien: dodatki, nie kryteria PDF.

## Migracja z aktualnego MDI

1. **Najpierw zgodność LAB1:** obecne MDI może tymczasowo realizować wymagane wielookienkowość/porównanie; stabilizować I/O, canvas i ręczny histogram.
2. Osobny, mały ticket: `GUI-001` dodaje `WindowManager` i testy cyklu życia bez usuwania obecnej ścieżki.
3. `GUI-002`: `LauncherWindow`, lista dokumentów i podstawowe akcje. `GUI-003`: prawdziwe top-level `ImageWindow` i podłączenie istniejącego `ImageCanvas`.
4. `GUI-004`: niemodalne histogram/LUT/operation tools. `UX-001`: układanie i synchronizowanie systemowych okien.
5. Odłączyć `QMdiArea` **dopiero po sprawdzonych testach regresji**; nie usuwać historycznych planów i nie rozbudowywać dwóch równoległych UI bez końca.
6. **Przed jakąkolwiek migracją** `GUI-000` zabezpiecza nietykalny tekst `O programie`; sam ten dokument zawiera jego dokładny kontrakt.

## Smoke testy GUI

1. Otwórz trzy różne obrazy; każde okno systemowe może mieć niezależną geometrię i aktywację z launchera.
2. Zminimalizuj launcher, operuj w ImageWindow, przywróć launcher; otwarte dokumenty nadal dostępne.
3. Zamknij jeden obraz, pozostałe działają; histogram związany z tym obrazem zamknięty/bezpiecznie odłączony. Zamknij narzędzie — obraz trwa.
4. W ImageWindow: Fit, 100%, fullscreen/Esc, 73%, `Ctrl+wheel`; zwykłe wheel scroll. Test na dwóch monitorach jeżeli dostępne.
5. Otwórz źródło, operand i wynik obok siebie; `WindowManager.arrange` nie wychodzi poza ekran. Link zoom/pan włącza i wyłącza synchronizację bez pętli sygnałów.
6. Ustawiaj próg przy **widocznym ręcznym histogramie**; wynik w osobnym oknie. Żaden obraz źródłowy się nie zmienia.
7. Uruchom `O programie` z launchera — tytuł i treść **byte-for-byte w UTF-8** identyczne z kontraktem, brak zmiany informacji o autorze/uczelni/prowadzącej.

**Release gate:** funkcje wymagane przez PDF blokują LAB1. Migracja pełnego systemu okien (`GUI-001..004`, `UX-001`) jest **docelową decyzją architektoniczną**, ale nie jest obowiązkowym warunkiem LAB1 v0.1.0, jeżeli aktualne MDI spełnia wszystkie wymagania kursu. `GUI-000` chroni treść About i jest twardym kryterium bezpieczeństwa zmian UI.


## Zaktualizowany UX — LAB 2 (checkpoint implementacji)

Niezależne `ImageWindow` dla obrazów szarych mają menu **LAB 2 — operacje na obrazach** prowadzące do niemodalnego `Lab2Window`. Launcher nadal służy wyłącznie do otwierania i aktywowania dokumentów. LAB 1, LUT i progowanie zachowują dotychczasowe działanie.

Okno LAB2 grupuje 15 akcji w jednym selektorze zadania: arytmetyka, logika, konwersja masek, wybór 16 masek dla konwolucji, Sobel, mediana i Canny. Przed wykonaniem pokazuje wyłącznie parametry właściwe danej operacji. Można wybierać i odświeżać listę otwartych operandów; błędy typu/wymiaru są zgłaszane jawnie, a wynik pojawia się w nowym oknie systemowym.

W konwolucji i medianie użytkownik zawsze widzi 3 strategie brzegów; wybrana macierz maski jest pokazana jako liczby. Dla masek 0/1 obraz widoczny jest w czerni/bieli (wartość 1 rysowana jako 255), natomiast oryginalne dane i wartości piksela pozostają 0/1.

**Status:** GUI zapisane w kodzie, czeka na testy Windows 11 (`docs/engineering/lab2-gui-smoke.md`).

## UI korekta 2026-11-20

W oknie obrazu **nie ma osobnego menu Progowanie**. Pozostaje otwarcie narzędzia `Histogram i progowanie` przez `Analiza`, bez zmiany jego działania. Dialog LAB 2 nie zawiera wyjaśnień technicznych o implementacji; zamiast tego prezentuje wybór operacji, odpowiednie parametry i macierz wybranej maski. Nazwy są krótkie i stosują znak `-` zamiast długich pauz. Dokumentacja funkcji: `docs/LAB2_JAK_KORZYSTAC.md`.

## Lab 3 - morfologia (2026-11-21)

Na jawne polecenie użytkownika dodano menu `Lab 3` w ImageWindow z wejściem
`Morfologia…`. Parametry zadania 3 są w dialogu modalnym względem źródłowego
okna obrazu (wyjątek od domyślnej niemodalności narzędzi). Dialog ma stały
nagłówek i stopkę, przewijany środek, wybór 4 operacji, 2 elementów 5x5
i podgląd macierzy. Po wykonaniu zamyka się; worker tworzy osobne okno wyniku.
Menu jest wyłączone dla RGB/RGBA. LAB2, histogram/LUT i About pozostają bez zmian.
Ręczny odbiór Windows oczekuje; instrukcja: `docs/LAB3_MORFOLOGIA.md`.
