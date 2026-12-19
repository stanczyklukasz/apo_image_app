# L3-005–007 — segmentacja GrabCut

## Goal

Akcja `Lab 3 → Segmentacja GrabCut…` uruchamia jedno narzędzie z wyborem
prostokąta i poprawkami obiektu oraz tła. Wynik to maska 0/255 w nowym oknie.

## Course requirements

`docs/requirements/lab-03.md` Z2 wymaga segmentacji grafowej. Korzystamy z
wariantu GrabCut dopuszczonego przez użytkownika zgodnie z omówieniem na
stronach 13–14 W3 i z zakresem OpenCV z DEC-10.

## Constraints

`cv2.grabCut` otrzymuje BGR i maskę czterech klas. Wczytane RGB/RGBA
konwertujemy do BGR, a szarość powielamy w trzech kanałach. Pędzle i
prostokąt działają we współrzędnych obrazu. Piksele źródłowe zostają bez zmian.

## Current state

Niemodalne narzędzia używają `WindowManager` i `ImageOperationJob`.
Zwykłe operacje zapisują wynik o pełnym kształcie źródła. GrabCut potrzebuje
maski 2D o wymiarach przestrzennych obrazu kolorowego.

## Design

Inicjalizacja prostokątem to `GC_INIT_WITH_RECT`. Ponowne obliczenie
używa ostatnich czterech klas maski z poprawkami i `GC_INIT_WITH_MASK`.
Worker zwraca etykiety narzędziu, a zwykłym dokumentem wynikowym jest maska
0/255. `OperationService` waliduje rozmiar i typ maski osobno.

## Implementation steps

1. Zapisać DEC-06, parametry i przepływ z W3.
2. Dodać czystą implementację GrabCut i testy dwóch wejść.
3. Dodać niemodalne narzędzie z prostokątem, pędzlami oraz iteracjami.
4. Sprawdzić przepływ dla konkretnych okien i zapis PNG.

## Tests and verification

Sprawdzić prostokąt i ponowne liczenie z poprawkami, twarde etykiety,
maskę 0/255, złe dane, konwersję kanałów i niezmienność źródła.
W Qt sprawdzić współrzędne po zoomie, opcje na obrazie kolorowym,
plik wynikowy i zamknięcie dokumentu. Uruchomić kontrole repozytorium.

## Progress

- [x] DEC-06
- [x] Algorytm i maska
- [x] Narzędzie i regresja

## Decisions / deviations

Start z prostokąta używa domyślnie pięciu iteracji. Użytkownik może zmienić
liczbę iteracji w tym samym oknie. Ponowne liczenie wykorzystuje maskę klas
i inicjalizuje modele na nowo po poprawkach.

## Result

Decyzję zapisano w DEC-06. Natywny smoke Windows zaliczył 18 testów,
a Qt offscreen zaliczyło 240 testów z pominięciem dwóch plików W2.
W pełnej kolekcji pytest pozostaje zastany błąd importu `sharpen_filter`.
Użytkownik zaakceptował algorytm i interfejs (`L3-006` i `L3-007`).
[Wyniki odbioru](../../backlog/lab-03.md#l3-006--grabcut-przez-opencv)
