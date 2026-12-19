# LAB4 zadanie 2. Detekcja prostych transformatą Hougha

## Pokaz w aplikacji

1. Uruchom `uv run apo` i otwórz [hough_proste.png](../resources/lab4/hough_proste.png).
2. W oknie obrazu wybierz **Analiza kształtu → Detekcja prostych (Hough)…** (w układzie LAB użyj **LAB 4**). Zostaw **Minimalną liczbę głosów** na 100 i kliknij **Wykonaj - nowy obraz**.
3. Na wyniku wskaż prostą poziomą, pionową i skośną. Szare piksele to krawędzie Canny, białe linie to proste Hougha. Każda kreska na obrazie wzorcowym ma dwie krawędzie, więc wynik pokazuje po dwie równoległe proste. W oknie narzędzia widać liczbę wykryć.
4. Ustaw próg 400 i uruchom ponownie. Narzędzie zgłosi **Brak wykrytych prostych**. Wróć do 100, a wynik zapisz poleceniem **Plik → Zapisz jako…** w oknie obrazu wynikowego.

## Jak działa detekcja

1. Aplikacja sprowadza obraz do szarości i wyznacza mapę krawędzi Canny z progami 50 i 150.
2. Standardowa transformata Hougha rozpatruje proste zapisane jako `x cos(θ) + y sin(θ) = ρ`. Każdy punkt krawędzi głosuje na proste, które mogą przez niego przechodzić. Rozdzielczość akumulatora to 1 px i 1°. Wykryte są proste z co najmniej tyloma głosami, ile ustawiono w oknie.
3. Z par `(ρ, θ)` aplikacja odtwarza proste i przycina je do granic obrazu. Dlatego wykryta prosta może być dłuższa od widocznego fragmentu krawędzi.

[Instrukcja LAB4, zadanie 2](Lab4_APOZ2026_2027.pdf#page=1) · [Standardowa transformata Hougha w OpenCV](https://docs.opencv.org/4.x/d9/db0/tutorial_hough_lines.html)
