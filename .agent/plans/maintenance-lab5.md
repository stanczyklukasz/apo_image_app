# Porządki i testy LAB5

## Goal

Spójne nazwy funkcji w aplikacji, jeden indeks dokumentacji i protokół testów
oparty na formularzu prowadzącej.

## Course requirements

`docs/requirements/lab-05.md`, PDF LAB5 i formularz oceny z pakietu prowadzącej.

## Constraints

Zachowanie algorytmów i kontrakt `O programie`. Oryginalne materiały prowadzącej
pozostają źródłami testów. Porównania dokładne wymagają odpowiadających wejść.

## Current state

Poszczególne funkcje działają przez niezależne okna. Nazwy części menu są numerami
laboratoriów. Repozytorium zawiera równoległe, historyczne opisy stanu.

## Design

Widoczne napisy nazywają funkcję lub podają warunek jej wykonania. README prowadzi
użytkownika, dokumentacja techniczna i decyzje są dostępne przez indeks w docs.

## Implementation steps

1. Przejrzeć kod, ujednolicić nazwy i usunąć zbędne komentarze.
2. Skonsolidować aktywną wiedzę i usunąć zbędne migawki.
3. Przejść ścieżki formularza, porównać pliki i sporządzić protokół.

## Tests and verification

Regresja Qt, test natywnych okien, porównanie obrazów bez kompresji stratnej
i testy walidacji wejścia.

## Progress

- [x] Kod i interfejs.
- [x] Dokumentacja.
- [x] Protokół LAB5.

## Decisions / deviations

Przypadki z brakującymi wejściami otrzymują osobny status w protokole.

## Result

[Protokół LAB5](../../docs/LAB5_PROTOKOL_TESTOW.md) zawiera dokładne
porównanie różnicy bezwzględnej i wyniki prób zastępczych dla pozostałych
pozycji. Menu okien obrazu używa nazw funkcji. Indeks dokumentacji w docs
zastąpił dawne migawki stanu.
