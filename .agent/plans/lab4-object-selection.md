# L4-001 — wybór obiektu binarnego

## Goal

`Lab 4 → Cechy obiektu…` wybiera obiekt z maski i podświetla jego
piksele w oknie źródła. Jedno narzędzie obsługuje obie polaryzacje.

## Course requirements

`docs/requirements/lab-04.md` Z1 wymaga pomiaru obiektu binarnego.
W4 na str. 4 wskazuje etykietowanie obiektów, a W3 na str. 9–10 opisuje
wydzielanie obrysu i rolę tła. Instrukcja LAB4 nie ma komentarzy osadzonych.
Adnotacje w W3 i W4 są odsyłaczami.

## Constraints

Źródło to maska 2D `uint8` w jednym kodowaniu 0/1 lub 0/255.
Narzędzie i nakładka należą do konkretnego `document_id`. Zamknięcie
narzędzia usuwa nakładkę.

## Current state

LAB3 tworzy maski binarne. `ImageView` już skaluje scenę w
współrzędnych pikseli, a `WindowManager` zarządza oknami i workerami.

## Design

`apo.algorithms.components` normalizuje polaryzację i etykietuje
składowe przez `cv2.connectedComponentsWithStats` z sąsiedztwem 8.
Worker dostarcza etykiety i statystyki. Niemodalne okno wybiera maskę
i liczbę pikseli, a `ImageView` pokazuje przezroczystą nakładkę.

## Implementation steps

1. Dodać walidację, polaryzację, etykiety i wybór maski.
2. Udostępnić pojedynczą akcję menu oraz podświetlenie.
3. Sprawdzić obie polaryzacje, zoom i cykl zamykania okien.
4. Zaktualizować backlog i zapisać wyniki.

## Tests and verification

Testy liczbowe sprawdzają osiem sąsiadów, rozłączne części znaku,
maskę pustą, statystyki i niepoprawne wejście. Testy Qt sprawdzają
menu, oba tryby wyboru, polaryzację i usunięcie podświetlenia.

## Progress

- [x] Etykietowanie i wybór
- [x] Okno, worker i nakładka
- [x] Regresja i dokumentacja

## Decisions / deviations

Przy jednej składowej wybór jest automatyczny. Przy kilku składowych
początkowy wybór to `Cała maska`, żeby np. dwukropek pozostał całością.

## Result

Automatyczny smoke natywnych okien Windows zaliczył 20 testów. Regresja
Qt offscreen zaliczyła 266 testów z pominięciem dwóch istniejących plików W2.
W pełnej kolekcji pytest pozostaje zastany błąd importu `sharpen_filter`.
Ruff, format i Pyright dla modułów etykietowania, okna, workera,
widoku i ich testów przeszły. Pełne kontrole repozytorium nadal zgłaszają
wcześniejsze błędy.
[Stan LAB4](../../backlog/lab-04.md#l4-001--maska-i-wybór-obiektu)
