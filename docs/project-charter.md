# Karta projektu: APO Studio

## Misja

Estetyczna, odporna na błędy, dydaktyczna aplikacja desktopowa do pracy na obrazach monochromatycznych/kolorowych, z pełnym zakresiem instrukcji LAB 1–6, w której można wyjaśnić i pokazać działanie każdego obowiązkowego algorytmu.

## Zakres umówiony

- Baza: `feat_apo1`.
- Python 3.14 (`uv`), PySide6, NumPy jako tablica danych i jawne indeksowanie.
- Odczyt plików OpenCV dozwolony; manualne algorytmy LAB1 i LAB2 zad.1; gotowe funkcje OpenCV dozwolone w LAB2 zad.2–5 na podstawie PDF. LAB3/4 rozpatrujemy osobno.
- Obrazy 8-bitowe szarości i RGB; `RGBA` w wejściu obsłużyć zgodnie z istniejącą implementacją i polityką kanału alfa; nie planować obrazów 16-bitowych bez potrzeby z PDF.
- 4 laboratoria algorytmiczne, 5. laboratorium: testy/prezentacja/dokumentacja, 6. laboratorium: finalny odbiór i dokumentacja.
- Obowiązujący zakres to dosłownie instrukcje laboratoryjne, nie projekty referencyjne ani robocze `.md`.
- Osobny, kompletny release dla każdego LAB (w razie LAB 5/6 odpowiednio QA/release).

## Poza zakresem do czasu zamknięcia LAB 1–4

- 16-bitowe obrazy, gamma jako rozszerzenie, filtry Prewitta/Robertsa nie wskazane w labie, watershed, analizator tekstury, AI/ML, pełna edycja obrazu jak w Photoshopie, prawdziwy wieloplatformowy deployment.
- Zmiana motywu light/dark — bonus po wymaganiach; ciemny motyw na starcie.
- Nienaruszająca wymogów optymalizacja na C++/GPU — opcjonalnie, tylko po testach ręcznych algorytmów.

## Zatwierdzony produkt GUI (UX-02)

Niewielki launcher, osobne okna systemowe dla każdego dokumentu, niezależne niemodalne okna narzędzi, wspólny `WindowManager`, standardowe widgety PySide6 i prosty dark mode. Równoczesne obrazy są wymogiem PDF; konkretny sposób okienkowy jest naszą decyzją. Dotychczasowy `QMdiArea` to tymczasowa implementacja, która może służyć LAB1 gate. Obejrzyj `docs/architecture/adr/0005-launcher-native-windows.md`. **Tytuł i treść „O programie” są niezmienne.**

## Zasada produktu

Jedno źródło może być widoczne w kilku podglądach, operacja daje nowy `ImageDocument`, a oryginał pozostaje niezmieniony. Brak danych w aktywnym dokumencie nie może wywrócić aplikacji. Każde okno i operacja mają jasny kontekst wybranego obrazu.

## Definicja sukcesu

1. Wszystkie testy akceptacyjne PDF wykonane z dowodami.
2. Brak zakazanych skrótów algorytmicznych (z uwzględnieniem dozwolonych wywołań OpenCV w LAB2 zad.2–5).
3. Histogram słupkowy narysowany ręcznie i statystyki poprawne.
4. Możliwość równoczesnego obejrzenia operandów i wyniku, 3 obowiązkowe tryby skali.
5. Dobre UX: wybór dokumentów, feedback, nieblokujący UI, walidacje, dostępność klawiaturą.
6. Pakiet Windows / kod / instrukcja użytkownika / testowe obrazy oraz demonstracja LAB 5/6.

## Standard poziomu dowodowego

- `VERIFIED_IN_CODE` = odczytany kod i testy; nie oznacza uruchomionego GUI.
- `VERIFIED_IN_TEST` = test rzeczywiście uruchomiony w danym środowisku.
- `VERIFIED_GUI` = ręczny smoke test w środowisku z PySide6.
- `REQUIREMENT` = treść instrukcji.
- `PROPOSAL` = wybór nasz, wymagający implementacji/uzgodnienia.
