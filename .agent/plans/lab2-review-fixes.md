# Poprawki okien i LAB2 po przeglądzie

## Goal

Okna po ułożeniu mają dostępne paski tytułu. Porównanie Leny po
mnożeniu pokazuje znak różnicy. Cztery filtry LAB2 są widoczne w menu.

## Course requirements

`docs/requirements/lab-01.md` Z1, `docs/requirements/lab-02.md` Z1 i Z3,
PDF LAB2 str. 1–2 oraz W2 str. 2.

## Constraints

Arytmetyka pracuje ręcznie na zgodnych obrazach szarości uint8 i nie
modyfikuje wejść. OpenCV jest dopuszczone dla filtracji LAB2.

## Current state

Układanie mierzy obszar klienta zamiast ramki. Różnica przycina wartości
ujemne, a otwarta lista operandów nie odświeża się po wykonaniu mnożenia.
Filtry są schowane pod konwolucją i brakuje poprawek W2.

## Design

WindowManager ustawia zewnętrzne ramki, a ImageWindow pamięta maksymalizację
sprzed pełnego ekranu. LAB2 używa dotychczasowego okna z preselektorem,
żywą listą operandów i podglądem maski wybranego filtra.

## Implementation steps

1. Dodać prezentację różnicy ze znakiem i sprawdzić ją na Lenie.
2. Wdrożyć maski i operacje W2, otworzyć je bezpośrednio z menu.
3. Poprawić obliczanie geometrii i powrót z pełnego ekranu.
4. Zweryfikować pełną kolekcję testów, ścieżki Windows i zapisać instrukcję.

## Tests and verification

Testy W2, wartości skrajne różnicy, proces mnożenia i porównania,
geometria ramek na Windows oraz istniejąca regresja repozytorium.

## Progress

- [x] Różnica i operandy.
- [x] Filtry W2 i wpisy menu.
- [x] Natywne okna.
- [x] Weryfikacja i instrukcja.

## Decisions / deviations

Podgląd ze znakiem mapuje stały zakres signed do 8 bitów ze środkiem 128.
Klasyczna różnica z obcięciem i różnica bezwzględna są dostępne w LAB2.

## Result

Pełny pytest zaliczył 328 testów. Natywna regresja Windows zaliczyła 26,
w tym mnożenie i różnicę na Lenie, osobne akcje filtrów, siatkę pięciu
okien i powrót z pełnego ekranu. Globalne kontrole Ruff i Pyright
zgłaszają jeszcze problemy w repozytorium.
[Instrukcja pokazu](../../docs/LAB2_JAK_KORZYSTAC.md)
