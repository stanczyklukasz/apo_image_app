# Docelowe menu APO Studio — launcher + osobne okna (UX-02)

To jest **plan**, nie stan kodu. LAB1–6 narzucają funkcje; nazwy menu/skrótów to wybory projektowe. `O programie` pozostaje słowo w słowo nienaruszalne (ABOUT-01).

## LauncherWindow — menu globalne

- **Plik:** Otwórz (`Ctrl+O`), Zakończ (z potwierdzeniem zamknięcia wszystkich okien).
- **Obrazy:** aktywuj wskazane okno, Duplikuj (`Ctrl+D`), Zapisz/Zapisz jako, Zamknij dokument, Zamknij wszystkie (akcje wymagające wyboru działają tylko na zaznaczonym dokumencie).
- **Okna:** aktywuj/przywróć, `Obok siebie`, `Kaskadowo`, opcjonalnie `Synchronizuj zoom i przesuwanie` dla jawnie wybranej pary/grupy.
- **Pomoc:** Skróty/Instrukcja, **O programie (tytuł i zawartość dokładnie jak w aktualnej implementacji)**.

Launcher pokazuje listę dokumentów; nie zawiera centralnego obszaru obrazów ani QSplitter.

## ImageWindow — menu w każdym oknie obrazu

- **Plik:** Zapisz (`Ctrl+S`), Zapisz jako (`Ctrl+Shift+S`), Zamknij to okno (`Ctrl+W`).
- **Obraz:** Duplikuj, Histogram i statystyki, LUT (prezentacja/edycja), operacje punktowe LAB1.
- **Operacje/Filtry/Segmentacja/Analiza:** zadania LAB2–4, podzielone na logiczne kategorie; każda akcja otwiera odpowiedni ToolWindow i działa na UUID danego obrazu albo jawnie wybranych operandach.
- **Widok:** Dopasuj (`Ctrl+0`), Oryginalny 100% (`Ctrl+1`), Pełny ekran (`F11`, `Esc`), Zoom +/− (`Ctrl++`/`Ctrl+-`), Skala procentowa, Ctrl+wheel do zoomu, zwykłe kółko przewija.
- **Pomoc:** skróty i ewentualnie oryginalny dialog O programie (bez zmiany tekstu).

## ToolWindow — widok i parametry

- **Histogram/LUT:** osobne niemodalne okna przypisane do konkretnego obrazu. Histogram ręczny (QPainter), widoczne statystyki, nawigacja w tabeli LUT, edycja kopii roboczej, reset; dodatkowa mapa `p→q` jako extra.
- **Progowanie LAB1:** próg w bezpośrednim kontekście **widocznego ręcznego histogramu**; wynik jako nowe ImageWindow.
- **LAB2:** operacje arytmetyczne 2–5 operandów, logiczne, wygładzanie, maski Laplasjanu/Sobela/Kirscha, mediana, Canny; walidacja rozmiarów, typów i parametrów.
- **LAB3:** rozciąganie zakresu, progowanie dwoma progami/Otsu/adaptacyjne/GraphCut, morfologia, szkielet.
- **LAB4:** cechy obiektów i eksport, Hough lub inpainting (wybór pozostaje otwarty).

## Prawda o obecnym GUI

Obecny kod `feat_apo1` ma jedno `MainWindow` z `QMdiArea`, Otwórz, Zapisz, Zapisz jako, Zamknij, Duplikuj, Wyświetl LUT, O programie. Akcje Obok siebie/Kaskadowo w MDI są zakomentowane. `LauncherWindow`, top-level `ImageWindow` i `WindowManager` to **nowe planowane moduły**, nie istniejące obecnie komponenty.
