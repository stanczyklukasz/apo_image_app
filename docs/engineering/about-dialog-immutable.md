# Kontrakt nienaruszalności dialogu „O programie”

**Twardy wymóg użytkownika.** Nie wolno zmieniać ani jednego znaku **tytułu** ani **treści** dialogu `O programie`. Dotyczy to również literówek, fleksji, kolejności, interpunkcji, numeru indeksu i końców linii. Zmiana technologii otwierania dialogu lub przeniesienie akcji do launchera nie jest zgodą na zmianę tekstu.

## Miejsce bazowe

- Plik: `app/src/apo/ui/main_window.py`.
- Metoda: `MainWindow._show_about()`.
- Wywołanie: `QMessageBox.about(self, title, text)`.
- Dokładny tytuł: `O programie`.
- SHA-256 pełnego tekstu (UTF-8): `ad9a82b46430cc762761ae6f2f48929494879ce71e7e5e227fbd718d330acb0a`.

## Oryginalna treść referencyjna — NIE EDYTOWAĆ

```text
Aplikacja została wykonana w ramach zajęć APO (Algorytmy Przetwarzania Obrazów) w semestrze zimowym 2026-2027 na Akademia WIT
Prowadząca: dr hab. Korzyńska Anna
Autorem kodu aplikacji jest: Łukasz Stańczyk (nr. indeksu: 17821)
```

Wariant w Markdown pokazuje identyczne znaki w obrębie zawartości bloku. Wymaganie testowe obejmuje oryginalny łańcuch `text` bez dodatkowego końcowego znaku nowej linii wnoszonego przez blok Markdown.

## Test regresji do wykonania podczas GUI-000

1. Odczytać `MainWindow._show_about` z istniejącego pliku jako źródło referencyjne przed migracją.
2. Przechwycić w teście `QMessageBox.about` (monkeypatch) i porównać tytuł z `O programie` oraz `sha256(text.encode("utf-8"))` z wartością powyżej; preferować również test pełnej równości `text` do stałej wzorcowej.
3. Ponowić test po przeniesieniu akcji `O programie` do `LauncherWindow`.
4. W raporcie PR wykazać, że zawartość jest identyczna. **Nie aktualizować checksumu w celu zalegalizowania przypadkowej zmiany.**

Ten kontrakt dotyczy tekstu, a nie starego sposobu wyświetlania dialogu. Nazwy klas i menu mogą się zmienić, sam tekst nie.
