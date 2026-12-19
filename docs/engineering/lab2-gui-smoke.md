# LAB 2 — lista testów GUI na Windows 11 x64

**Status:** przygotowane do ręcznego odbioru; nie wykonane w aktualnym środowisku (brak PySide6). **Nie zatwierdzać wydania `v0.2.0`, dopóki testy nie zostaną wykonane.**

## Uruchomienie

```powershell
uv sync --group dev
uv run apo
uv run pytest -ra
uv run ruff check .
uv run ruff format --check .
uv run pyright
```

## Kontrola uproszczonego interfejsu

- [ ] W **Analiza → Histogram i progowanie…** ustaw próg i sprawdź oba rodzaje wyniku. W układzie LAB otwórz **Analizę** z **LAB 1**.
- [ ] W dialogu LAB 2 nie ma zbędnego panelu opisującego implementację lub to, czy OpenCV jest dopuszczone. Widoczne pozostają wyłącznie wymagane pola i podgląd maski.
- [ ] Nazwy w interfejsie używają krótkiego łącznika `-`, a nie długich pauz.
- [ ] Tekst `O programie` jest identyczny z zamrożonym wzorcem.

## Operacje i oczekiwane wyniki

- [ ] Otwórz `lab2_arytmetyka_A.png` i `lab2_arytmetyka_B.png`. W pierwszym oknie wybierz **Arytmetyka i filtry → Wszystkie operacje… → Dodaj 2-5 obrazów** lub **LAB 2 → Dodaj 2-5 obrazów…** i sprawdź listę dodatkowych obrazów.
- [ ] Dodaj A + B z wysyceniem. Sprawdź, że piksele o sumie ponad 255 mają wartość 255, a oryginały pozostają bez zmian.
- [ ] Dodaj A + B bez wysycenia, porównaj obraz wynikowy. W tej wersji **każdy operand jest uprzednio liniowo zawężany do zakresu 0..floor(255/N)**.
- [ ] Otwórz łącznie pięć monochromatycznych obrazów, wybierz cztery dodatkowe i sprawdź sumę pięciu.
- [ ] Dodaj i pomnóż przez stałą. Sprawdź wysycenie i wariant bez wysycenia; sprawdź ujemną stałą.
- [ ] Sprawdź oba tryby różnicy oraz przełączenie kolejności A - B / B - A po pomnożeniu Leny przez 4. [Kroki pokazu](../LAB2_JAK_KORZYSTAC.md#lena-po-mnożeniu-przez-4)
- [ ] Wczytaj obraz o innym wymiarze lub RGB. Upewnij się, że nie pojawia się na liście zgodnych operandów.
- [ ] Sprawdź NOT/AND/OR/XOR dla obrazów monochromatycznych. Załaduj `lab2_maska_01.png` i `lab2_maska_0255.png`, przetestuj konwersję 0/1↔0/255 oraz czytelność maski 0/1 (widok 1=biały, dane nadal 1).
- [ ] Filtry: sprawdź maski uśredniające, ważone i Gaussa; trzy warianty Laplasjanu; Sobel Gx i Gy; gradient Sobela oraz wszystkie osiem kierunków Kirscha. Upewnij się, że w dialogu widoczna jest macierz maski.
- [ ] Zmień strategię brzegów: stała ramka wejściowa, stała ramka wyniku, odbicie `BORDER_REFLECT`. Dla obu opcji stałej ustaw wartość np. 37 i sprawdź różnicę w narożnikach.
- [ ] Na `lab2_szum_impulsowy.png` uruchom medianę 3×3, 5×5, 7×7, 9×9, z wszystkimi trzema strategiami brzegów.
- [ ] Na `lab2_krawedzie.png` uruchom Canny; ustaw różne progi i sprawdź, czy powstaje nowy obraz krawędzi.
- [ ] Ponownie otwórz histogram i LUT obrazu z LAB 1; sprawdź, że działają jak wcześniej, także osobne histogramy RGB/RGBA.
- [ ] Otwórz `O programie`. Porównaj treść z `docs/engineering/about-dialog-immutable.md`. Żaden znak nie może się różnić.
- [ ] Zamknij obraz źródłowy i sprawdź zachowanie powiązanego okna operacji. Zamknij program i uruchom ponownie bez błędów.

## Raport

Do protokołu odbioru dopisz: data, Windows 11 build, Python/uv, testy PASS/FAIL, lista usterek i ewentualny tag Git. Zrzuty ekranu dla każdego zadania LAB2 i przykłady wejście/wynik powinny znaleźć się w dokumentacji oddawanej prowadzącej.

## Odbiór nowego układu dialogu LAB 2

- [ ] Uruchom `Arytmetyka - dodaj 2-5 obrazów`. Na górze widać wybór operacji, niżej jednowierszowy `Obraz A`, potem listę dodatkowych obrazów, na końcu parametry.
- [ ] Wybierz `NOT`, `Dodaj liczbę całkowitą`, `Wygładzanie`, `Mediana` i `Canny`. Nie zmienia się wysokość dialogu ani położenie `Obraz A`.
- [ ] Otwórz lub utwórz zgodny obraz przy otwartym formularzu. Lista operandów ma zaktualizować się od razu i zachować poprzedni wybór.
- [ ] `Wykonaj - nowy obraz` i `Zamknij` pozostają w dolnej stopce niezależnie od operacji. Po zmniejszeniu wysokości okna można przewijać środkową zawartość, ale nie stopkę.
- [ ] Przy długiej nazwie obrazu A pasek nagłówka nie rośnie. Pełną nazwę można odczytać w podpowiedzi.
- [ ] Podgląd pokazuje macierz 3×3 lub 5×5. Sprawdź dzielnik filtra ważonego po zmianie `k`, oba kierunki Sobela i ukrycie `n` przy odbiciu lustrzanym.
- [ ] Zastosuj `Odśwież listę obrazów` po otwarciu kolejnego pliku; odświeżanie nie usuwa wybranych wcześniej dokumentów, jeśli nadal są otwarte.
- [ ] `O programie` jest identyczne z oryginałem. Progowanie i LUT działają jak w LAB 1.

## Weryfikacja pustej sekcji parametrów (poprawka UX)

- [ ] Dla `NOT`, `Różnica A-B`, `Różnica bezwzględna`, `AND`, `OR`, `XOR` oraz dwóch konwersji masek **nie jest widoczna ramka `Parametry` ani napis `Brak dodatkowych parametrów`**.
- [ ] Dla `Różnica`, `AND`, `OR`, `XOR` widać sekcję `Dodatkowe obrazy`, ale nie sekcję `Parametry`.
- [ ] Dla `Dodaj 2-5 obrazów`, `Dodaj liczbę`, `Pomnóż przez liczbę`, `Konwolucja`, `Sobel - moduł gradientu`, `Mediana`, `Canny` pojawia się sekcja `Parametry` z właściwymi polami.
- [ ] Przełączenie pomiędzy operacjami z parametrami i bez nich nie zmienia samoczynnie rozmiaru okna, położenia nazwy obrazu A ani stałej stopki z przyciskami.
