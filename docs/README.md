# Instrukcja obsługi APO Studio

[Uruchomienie](../README.md#uruchomienie) · [Docker i dostęp z przeglądarki](docker.md) · [Próby LAB5](LAB5_PROTOKOL_TESTOW.md) · [Wymagania](requirements/README.md) · [Architektura](architecture/overview.md)

## Otwieranie, zapis i porównanie obrazów

1. Kliknij **Otwórz obrazy…** w oknie startowym i wybierz pliki BMP, TIFF, PNG lub JPEG.
2. Pracuj w oknie wybranego obrazu. **Plik → Zapisz jako…** zapisuje wynik w wybranym formacie, a **Obraz → Duplikuj obraz** tworzy niezależną kopię.
3. Z menu **Widok** ustaw **Dopasuj do okna**, **Oryginalny rozmiar 100%** lub **Pełny ekran**. Skróty to Ctrl+0, Ctrl+1 i F11. Esc kończy pełny ekran. Ctrl+kółko zmienia zoom.
4. W oknie startowym wybierz **Okna → Ułóż obok siebie / siatka** albo **Ułóż kaskadowo**. Dwuklik w liście aktywuje wybrany obraz. Tryb **Synchronizuj powiększenie i przesuwanie** pozwala porównać ten sam fragment w kilku obrazach.

## Mapa menu okna obrazu

Wybierz **Widok → Układ menu → Menu ogólne** lub **Menu LAB**. Przy pierwszym uruchomieniu obowiązuje **Menu ogólne**. Aplikacja stosuje wybór we wszystkich oknach obrazów i zapamiętuje go na następne uruchomienie.

| Menu ogólne | Menu LAB | Funkcje |
|---|---|---|
| **Analiza** | **LAB 1 → Analiza** | Histogram ze statystykami i progowaniem (Ctrl+H) oraz tablica LUT (Ctrl+L). Dla RGB i RGBA otwierają się histogramy poszczególnych kanałów. |
| **Przekształcenia** | **LAB 1** | Negacja, redukcja poziomów szarości, rozciąganie i wyrównywanie histogramu. |
| **Arytmetyka i filtry** | **LAB 2** | Arytmetyka, logika, konwersje masek i filtry. W menu ogólnym pełną listę otwiera **Wszystkie operacje…**. W menu LAB operacje bitowe i konwersje są w podmenu **Logika i maski**. |
| **Segmentacja** | **LAB 3** | Rozciąganie między zakresami, dwa progi, Otsu, progowanie adaptacyjne, GrabCut, morfologia i szkieletyzacja. |
| **Analiza kształtu** | **LAB 4** | Pomiary wybranego obiektu binarnego z zapisem CSV oraz detekcja prostych Hougha. |

## Przykłady do wykonania

- **Histogram i LUT.** Otwórz przykład dwumodalny, zawężony lub pełnozakresowy. W **Analizie** otwórz histogram przed przekształceniem i po nim. Przy progowaniu ustaw wartość na histogramie, a następnie wybierz wynik binarny lub odwrotny. [Przykłady wejściowe](../app/tests/fixtures/images/README.md)
- **Arytmetyka i filtry.** Pomnóż szarą Lenę przez 4 i porównaj oba obrazy. Dla filtrów ustaw wariant maski i sposób obsługi brzegu. [Instrukcja LAB2](LAB2_JAK_KORZYSTAC.md)
- **Maski i segmentacja.** Przy dwóch progach ustaw dolny i górny, a przy Otsu odczytaj wybrany próg z nazwy wyniku. W GrabCut obejmij obiekt prostokątem, wykonaj segmentację i w razie potrzeby zaznacz pędzlem poprawki. [Morfologia](LAB3_MORFOLOGIA.md)
- **Cechy i proste.** Zmierz cały dwukropek lub pojedynczą kropkę i zapisz CSV. Na wzorcu prostych porównaj wyniki Hougha dla dwóch progów głosów. [Pomiary](LAB4_ZADANIE_1_POKAZ.md) · [Detekcja prostych](LAB4_ZADANIE_2_POKAZ.md)

## Dokumentacja techniczna i odbiór

- [Wymagania, źródła i decyzje](requirements/README.md) · [Dziennik decyzji](decisions/decision-log.md)
- [Algorytmy i polityka bibliotek](engineering/algorithm-design-notes.md) · [Macierz wymagań](requirements/traceability.md)
- [Plan testów](engineering/test-plan.md) · [Protokół LAB5](LAB5_PROTOKOL_TESTOW.md)
- [Kontrakt „O programie”](engineering/about-dialog-immutable.md)
