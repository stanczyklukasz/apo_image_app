# Wyświetlanie tablicy LUT aktywnego obrazu

## Goal
Akcja Obraz → Wyświetl tablicę LUT… pokazuje przewijaną tabelę liczników aktywnego obrazu.

## Course requirements
`docs/requirements/lab-01.md`, zadanie 2: ręczna tablica histogramu szarości i koloru,
prezentacja całej tablicy. `docs/requirements/algorithm-policy.md`, zasady ręcznych obliczeń.
`docs/requirements/menu_items.md`, polecenia dotyczą aktywnego dokumentu.

## Constraints
Python 3.14.5; bez nowych zależności. Bez cv2.calcHist, numpy.histogram/bincount ani redukcji.
Ten krok obejmuje odczyt tabeli. Semantyka edycji wymaga osobnego ustalenia (B07–B09).

## Current state
Workspace wybiera aktywny dokument, GUI ma menu Obraz z duplikacją. histogram.py jest szkieletem.
Obrazy: uint8, szarości (H,W), RGB (H,W,3) lub RGBA (H,W,4). Menu Okno obecnie zakomentowane
przez użytkownika; zachowujemy ten stan.

## Design
- algorithms/histogram.py: czysta funkcja count_histogram, jawne pętle i liczniki int64.
  Wynik (256,1) dla szarości, (256,3) dla RGB/RGBA. Alfa nie jest poziomem koloru;
  liczymy RGB wszystkich pikseli, również przezroczystych, bez ważenia przez alfa.
- application/workspace_service.py: wywołanie algorytmu dla konkretnego UUID.
- ui/lut_dialog.py: modalna tabela do odczytu, poziomy 0–255, nazwa dokumentu i liczba pikseli.
- ui/main_window.py: akcja dostępna tylko z aktywnym obrazem; snapshot kontekstu przy otwarciu.

## Implementation steps
1. Zaimplementować algorytm i testy ręcznie sprawdzalnych macierzy.
2. Podłączyć usługę i dialog do aktywnego dokumentu.
3. Sprawdzić kontekst wielu obrazów, przewijanie i brak edycji pikseli.
4. Uaktualnić instrukcję menu, README i checklistę B01–B06.

## Tests and verification
Testy szarości, RGB/RGBA, 0/255, ponad 255 liczników, nieciągłej tablicy, błędów i niezmienności
źródła. GUI: przełączanie obrazów i właściwe liczniki, ostatni wiersz po przewinięciu, stan akcji.
Wymagane: uv run pytest, ruff check, ruff format --check, pyright.

## Progress
- [x] Przeczytano wymagania i aktualny kod.
- [x] Zaimplementowano liczenie oraz prezentację.
- [x] Sprawdzono zachowanie i wymagane kontrole.
- [x] Uaktualniono dokumentację.

## Decisions / deviations
LUT oznacza liczniki histogramu zgodnie ze specyfikacją, a nie tablicę przekodowania.
Obsługa alfa jest jawnym założeniem technicznym; PDF nie definiuje jej semantyki.
Zachowano zakomentowane menu Okno. Starszy test wyboru obrazu układa podokna bezpośrednio
przez QMdiArea, aby sprawdzać kliknięcie bez oczekiwania nieobecnej pozycji menu. Poprawiono
oczekiwany znak w tytule okna w drugim istniejącym teście. Usunięto nieużywaną zmienną
has_documents pozostałą po zakomentowaniu menu; było to konieczne do przejścia ruff.

## Result
Dostarczono B01–B06: ręczne liczenie histogramu i modalną, przewijaną tabelę aktywnego obrazu.
Algorytm w apo.algorithms, wywołanie po UUID w apo.application, prezentacja w apo.ui.
Nie użyto żadnego bibliotecznego algorytmu histogramu. Nie zmieniono pikseli ani aktywnego
kontekstu przy analizie. Tabela obecnie tylko do odczytu; edycja wymaga ustalenia B07.
Kontrole: uv run pytest — 90 testów przeszło; ruff check — bez błędów; ruff format --check —
63 pliki poprawnie sformatowane; pyright — 0 błędów i ostrzeżeń. GUI sprawdzono w offscreen,
bez ręcznej oceny na pulpicie.
