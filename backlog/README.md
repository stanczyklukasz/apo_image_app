# Plan prac APO Studio od LAB3

Plan powstaje na podstawie aktualnych instrukcji laboratoriów, wykładów W3 i W4,
projektu studenckiego oraz kodu na gałęzi `feature/lab3`. Obejmuje realizację
LAB3 i LAB4 oraz przygotowanie ich do testów i oddania na LAB5 i LAB6.

| Dokument | Zawartość |
|---|---|
| [LAB3](lab-03.md) | Rozciąganie histogramu, cztery metody segmentacji, morfologia, szkieletyzacja |
| [LAB4](lab-04.md) | Analiza obiektu binarnego, eksport i wybór drugiej funkcji |
| [Refaktoryzacja OpenCV](opencv-refactor.md) | Dwa progi i Otsu oraz dobór gotowych funkcji do pozostałych zadań |
| [Backlog CSV](backlog.csv) | Identyfikatory, zależności, priorytety i statusy ticketów |
| [Epiki](epics.md) | Indeks pozostałego zakresu projektu |

## Podstawa planu

| Źródło | Wniosek dla realizacji |
|---|---|
| [PDF LAB3](../docs/Lab3_APOZ2026_2027.pdf), str. 1 | Cztery zadania za 8 pkt. Segmentacja za 4 pkt obejmuje dwa progi użytkownika, Otsu, progowanie adaptacyjne i GraphCut. |
| [PDF LAB4](../docs/Lab4_APOZ2026_2027.pdf), str. 1 | Dwa zadania za 5 pkt. Wektor cech, eksport tekstowy, próby na figurach i znakach, a następnie jedna z opcji Hough lub inpainting. |
| [W3, 3z4](../docs/lectures/AlgorytmyPO-Z-2026_2027_3z4_W3seg_anal_grabcut_impating.pdf), str. 2–6, 9–15 | Definicje progowania, pomiarów i segmentacji. Zestawienia zadań na str. 2–3 różnią się od aktualnych PDF. Obowiązuje punktacja i zakres PDF. GraphCut przypada na LAB3, a wybór LAB4 zad. 2 obejmuje Hougha i inpainting. W3 na str. 13 opisuje osobno GraphCut dla szarości i GrabCut dla koloru. |
| [W4, 4z4](../docs/lectures/AlgorytmyPO-Z-2026_2027_4z4rozp%20AI.pdf), str. 1–4, 7–12 | Klasyczny ciąg segmentacja → pomiar cech → ewentualna klasyfikacja. W LAB4 kończymy na pomiarze i eksporcie. W4 daje metodę weryfikacji wyników, walidacji na przykładach oraz przygotowania prezentacji i dokumentacji. |
| [Kod legacy](../docs/legacy/StudentProject.py#L2721) i [podręcznik](../docs/legacy/Dokumentacja.pdf#page=5) | Punktem odniesienia są polecenia dostępne od razu z menu, krótki formularz tylko tam, gdzie są parametry, i osobne okno wyniku. Podręcznik pokazuje uruchomienie, mapę menu oraz przykłady ze zrzutami. |

### Co wynika z porównania z legacy

| Obszar | Legacy | Plan w APO Studio |
|---|---|---|
| Okna i akcje | Menu w górze okna, krótkie formularze i od razu widoczny wynik | Bezpośrednie akcje w menu konkretnego obrazu. Operacje bez parametrów uruchamiane z menu, pozostałe mają jeden formularz. |
| Wybór źródła i błędy | Operacje jednoargumentowe zwykle biorą najnowszy plik, błędy trafiają do konsoli | Akcja używa `document_id` okna, z którego ją wywołano. Błędy w formularzu lub w komunikacie aplikacji. |
| Progowanie | Cztery pola rozciągania, dwa pola progu z zachowaniem szarości, adaptacyjne i Otsu przez OpenCV | Rozciąganie z czterema polami, binarny przedział przez `inRange` według W3 oraz Otsu i progowanie adaptacyjne przez OpenCV. [Podręcznik, str. 8 i 14–15](../docs/legacy/Dokumentacja.pdf#page=8) |
| Morfologia i szkielet | Romb/kwadrat, a szkielet przez pętlę morfologiczną z maską 3×3 | Krzyż/prostokąt 5×5 z OpenCV. Bezpośrednia akcja szkieletyzacji. [Kod morfologii](../docs/legacy/StudentProject.py#L1905) · [Kod szkieletu](../docs/legacy/StudentProject.py#L2087) |
| Zakres kursu | Przykład zawiera m.in. wododział i płaszczyzny bitowe | Instrukcje tegoroczne wyznaczają zakres. Projekt studencki służy jako wzorzec obsługi i dokumentacji. Implementacje tworzymy w obecnych modułach PySide6 i NumPy. |

Algorytmy w `apo.algorithms` mogą korzystać z OpenCV od LAB2 zad. 2,
w tym w LAB3 i LAB4. Chronione algorytmy LAB1 i LAB2 zad. 1 są ręczne.
[Polityka algorytmów](../docs/requirements/algorithm-policy.md) · [Plan refaktoryzacji](opencv-refactor.md)

## Zasady obsługi

- Launcher otwiera pliki i pokazuje listę dokumentów. Każdy obraz ma własne
  okno systemowe, standardowe menu, zoom i zapis jak dziś.
- Nowe zadania są w pierwszym poziomie menu `Lab 3` i `Lab 4` okna obrazu.
  Separatory grupują operacje. Kliknięcie prowadzi do wyniku albo do jednego
  okna z parametrami i przyciskiem wykonania. Szczegółowe pozycje są w planach
  obu laboratoriów.
- Formularz pokazuje nazwę źródła oraz parametry danej akcji. Ustawienia
  początkowe pozwalają od razu wykonać typową operację. Dodatkowe pola pojawiają
  się tylko wtedy, gdy są potrzebne.
- Obliczenia wykonuje worker, a wynik obrazowy otwiera się jako osobny
  dokument. Raport cech ma własne niemodalne okno z akcją eksportu.
- Używamy istniejących standardowych kontrolek i ciemnego stylu PySide6.
  Ręczny histogram LAB1, jego progowanie, LUT i kontrakt `O programie`
  wchodzą do regresji GUI. [Zasady UI](../docs/design/ux-ui-spec.md)

## Kolejność realizacji

1. **Stan bazowy.** W `L2-015` rozstrzygnąć rozbieżności W2 między kodem
   i śledzonymi testami, przywrócić pełną kolekcję pytest oraz wykonać
   oczekujący smoke Windows. Po dodaniu `kirsch_filter` brakuje jeszcze
   wariantów W2 dla wyostrzania, wygładzania i Sobela oraz jest rozbieżność
   15/17 pozycji w selektorze. Użytkownik zlecił także `L3-004`
   przed formalnym odbiorem LAB2.
   [Checkpoint](../CHECKPOINT.md) · [Plan wydań](../docs/releases/release-plan.md)
2. **LAB3 Z1 — zamknięte.** Bezpośrednia akcja w menu `Lab 3` przeszła test
   integracyjny, a użytkownik zaakceptował zadanie.
3. **LAB3 Z2.** Migracje dwóch progów i Otsu na OpenCV zostały zamknięte
   jako `L3-014` i `L3-015`. Progowanie adaptacyjne jest zaimplementowane
   i przeszło automatyczny smoke Windows. W `L3-005` pozostaje wybór
   wariantu GraphCut.
   [Plan i wyniki odbioru](opencv-refactor.md)
4. **LAB3 Z4.** Dodać szkieletyzację. Morfologia (Z3) ma już akceptację
   prowadzącej. W `L3-012` i `L3-013` zebrać materiały demonstracyjne
   i wyniki regresji całego LAB3. [Odbiór morfologii](../docs/LAB3_MORFOLOGIA.md)
5. **LAB4 Z1.** Ustalić definicje pomiarów i wybór obiektu, policzyć cechy,
   dodać okno wyników i eksport, sprawdzić figury oraz znaki.
6. **LAB4 Z2.** Potwierdzić wybór w `DEC-08`. Proponowany Hough łączy się
   z istniejącą mapą krawędzi z Canny z LAB2. Po wybranej funkcji wykonać
   regresję i odbiór LAB4.

## Testy, prezentacja i oddanie według W4

Testy liczbowe i ocena pracy użytkownika mają różne cele. Dla każdej akcji
przygotowujemy mały przykład z wyliczonym wynikiem oraz przykład demonstracyjny,
na którym tester sam wybierze akcję i zapisze wynik. Dla segmentacji dołączamy
maskę referencyjną. Na tym samym obszarze porównujemy piksele obiektu i tła,
zapisując TP, TN, FP i FN. Na idealnych danych kontrolnych testujemy dokładny
wynik. Na zdjęciach zapisujemy parametry i wskazujemy nadmiarowe oraz pominięte
fragmenty. Dla LAB4 porównujemy cechy z obliczeniem ręcznym i sprawdzamy import
CSV w Excelu. [W4, str. 7–10](../docs/lectures/AlgorytmyPO-Z-2026_2027_4z4rozp%20AI.pdf#page=7)

| Etap | Konkretne działanie | Dowód zakończenia |
|---|---|---|
| `L5-001–003` | Przekazać wyznaczonemu testerowi aplikację, przykłady wejściowe, oczekiwane wyniki i krótką listę czynności. Zanotować rozbieżności, naprawić błędy i powtórzyć testy. | Protokół wzajemnych testów z wersją, wejściem, parametrami, wynikiem i statusem poprawek. |
| `L5-004–006` | Przygotować opis menu z krótkim scenariuszem każdej funkcji. Pokazać etapy od wczytania obrazu, przez segmentację, do wektora cech i eksportu. Dołączyć przykłady ograniczeń metod. | Instrukcja z obrazami, zrzutami i indeksem, scenariusz prezentacji, odnotowany odbiór. [PDF LAB5](../docs/LAB5_APOZ2026_2027.pdf) |
| `L6-001–006` | Przygotować kod, aplikację i wersję wykonywalną oraz instrukcję użytkownika. Na czystym Windows sprawdzić uruchomienie, zapis obrazu i eksport tabeli. | Sprawdzony komplet do przekazania przez Teams zgodnie z instrukcją. [PDF LAB6](../docs/LAB6_APOZ2026_2027.pdf) |
