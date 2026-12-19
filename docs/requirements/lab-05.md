# LAB5 — kanoniczna specyfikacja na podstawie PDF

Źródło: `docs/LAB5_APOZ2026_2027.pdf`; punktacja: **ocena wzajemna do 12 pkt; osobne tabele 10/25/15 pkt**. To jest **wymaganie**, nie raport implementacji.

## Zakres i kryteria odbioru

### Pkt 1

Wzajemne testowanie wygenerowanych obrazów, analiza błędów i ich poprawianie.

### Pkt 2–3

Prezentacja aplikacji i opis programu.

### Rubryka

Prezentacja: organizacja 3, kompletność 2, sposób 2, zrozumienie 3; kod: struktura, komentarze, zmienne, parametry, funkcjonalność i grafika UI, odporność na błędy; dokumentacja: organizacja, kompletność, obrazy, screeny/menu, szata graficzna.

## Backlog implementacyjny

| ID | Zakres | Warunek odbioru | Status |
|---|---|---|---|
| L5-001 | Scenariusze wzajemnych testów | Inny tester wykonuje LAB1–4 i zapisuje wynik | PARTIAL |
| L5-002 | Błędy i poprawki | Każdy krytyczny bug ma reprodukcję, test regresyjny i status | NOT_STARTED |
| L5-003 | Odporność na błędy | Brak crash w testach negatywnych, czytelne komunikaty | NOT_STARTED |
| L5-004 | Opis menu i instrukcja użytkownika | Dokumentacja kompletna z menu i przykładami | PARTIAL |
| L5-005 | Prezentacja z kryteriami 10 pkt | Dema wszystkich laboratoriów, mieści się w wyznaczonym czasie | NOT_STARTED |
| L5-006 | Tag v0.5.0 QA | QA zaakceptowana, brak blockerów, tag v0.5.0 | NOT_STARTED |

## Gate wydania

[Próby według formularza](../LAB5_PROTOKOL_TESTOW.md) · [Instrukcja użytkownika](../README.md)

- [ ] Każdy wymagany algorytm poprawny na małej macierzy z wynikiem kontrolnym.
- [ ] Wszystkie wymagane parametry da się ustawić w GUI; błędy pokazują komunikaty.
- [ ] Obraz źródłowy i wynik można równocześnie zobaczyć i zapisać.
- [ ] Policy review: brak zakazanych procedur i magicznych wywołań w kodzie produkcyjnym.
- [ ] Testy jednostkowe, integracyjne, GUI (na środowisku z PySide6) i manualny smoke zakończone.
- [ ] Zrzuty ekranu, własne dane testowe i komentarze do algorytmów dołączone.
- [ ] Changelog, commit i tag wydania.
