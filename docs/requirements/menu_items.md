# Menu aplikacji

W menu są następujące pozycje:

1. Plik:
   1. Otwórz… (Ctrl+O) — wybór jednego lub kilku obrazów; każdy otwierany w osobnym podoknie.
   2. Zapisz (Ctrl+S) — zapis aktywnego obrazu; dla duplikatu bez ścieżki wybór nowej nazwy.
   3. Zapisz jako… (Ctrl+Shift+S) — zapis aktywnego obrazu pod wybraną nazwą i w wybranym formacie.
   4. Zamknij obraz (Ctrl+W) — zamknięcie aktywnego podokna i dokumentu.
   5. Zakończ — kończy aplikację.

2. Obraz:
   1. Duplikuj (Ctrl+D) — kopia aktywnego obrazu z niezależną tablicą pikseli i bez ścieżki źródła.
   2. Wyświetl tablicę LUT… — tabela liczników histogramu aktywnego obrazu (poziomy 0–255).
      Szarości: liczba pikseli; kolor: osobne kolumny R/G/B. Przewijanie daje dostęp do całej
      tabeli. Okno zawiera nazwę obrazu i liczbę pikseli; obecnie dane są tylko do odczytu.
      Dla RGBA zliczane są wszystkie piksele RGB, również przezroczyste, bez kanału alfa.

3. Okno:
   1. Obok siebie — rozmieszcza otwarte podokna obok siebie.
   2. Kaskadowo — rozmieszcza otwarte podokna kaskadowo.

4. O programie — otwiera okno modalne/dialogowe #Dialog-001.

Kliknięcie podokna wybiera aktywny obraz (kontekst poleceń z menu). Bez aktywnego obrazu
zapis, duplikacja, wyświetlanie LUT i zamknięcie obrazu są nieaktywne. Zamykanie jednego obrazu pozostawia inne.
Obsługiwany zapis szarości/RGB: PNG, BMP, JPG/JPEG, TIF/TIFF; RGBA: PNG.
Anulowanie lub błąd zapisu nie zmienia ścieżki ani nazwy dokumentu.


## Okna dialogowe
### Dialog-001
Zawiera informacje oraz opis:
```text
Aplikacja została wykonana w ramach zajęć APO (Algorytmy Przetwarzania Obrazów) w semestrze zimowym 2026-2027 na Akademia WIT. Pod okiem prowadzącej Pani dr hab. Korzyńska Anna.
Autorem kodu aplikacji jest: Łukasz Stańczyk (nr. indeksu: 17821).
```
