# LAB 2 - checkpoint korekt interfejsu 2026-11-20

Zmiana jest kosmetyczna i nawigacyjna, bez modyfikowania algorytmów.

1. Usunięto osobną pozycję `Progowanie` z menu okna obrazu. Nadal korzystamy z `Analiza / Histogram i progowanie` dla obrazów szarych.
2. Usunięto `help` z okna LAB 2 i opisy rodzaju `cv2.Canny dopuszczona`, `LAB 2 z3/z4 OpenCV dozwolone`. Zachowano panel wyboru operacji, niezbędne parametry, operandy i podgląd maski.
3. Skrócono oznaczenie checkboxa do `Wysycenie (0-255)` oraz nazwy metod brzegowych.
4. W plikach Pythona aplikacji zastąpiono długie pauzy zwykłym `-`, bez modyfikowania zamrożonej zawartości `O programie`.
5. Dodano wyjaśnienie wszystkich operacji: `docs/LAB2_JAK_KORZYSTAC.md`.
6. Zmodyfikowano testy GUI i dodano testy statyczne. PySide6/Windows wymagają jeszcze smoke testu.

Nie zmieniano `algorithms/arithmetic.py`, `algorithms/logic.py` ani `algorithms/filters.py` w logice obliczeń. Do sprawdzenia pozostaje odbiór wyników i całego LAB 2 na Windows 11.
