# Plan migracji dokumentacji istniejącego `feat_apo1`

Ten pakiet nie usuwa historii i istniejącego kodu. Jednak w starej bazie są materiały, które **nie mogą być normatywnymi wymaganiami dla kolejnych ticketów**:

- `docs/requirements/lab-02.md` ... `lab-06.md` — szkice po wykładach, zastępowane nowymi specyfikacjami z PDF.
- `docs/requirements/menu_items.md` — opis MDI i zakomentowanego menu Okno, zastąpiony projektowanym menu z tego pakietu.
- `.agent/plans/lab-01-male-kroki.md` — historyczna lista pracy i MDI, nie źródło decyzji o docelowym GUI.
- `.agent/plans/open-image-without-cv2.md` — historyczna rozważana ścieżka; **teraz OpenCV można użyć do dekodowania plików**.
- Istniejący `README.md` w bazie wspomina zakomentowane „Okno”; opis realnej implementacji trzeba aktualizować przy konkretnych PR.

## Zalecenie

1. Wprowadzić nowe dokumenty i zaznaczyć stare ExecPlans jako `SUPERSEDED` bez kasowania ich z Git.
2. `docs/requirements/traceability.md` oraz aktualny PDF to baza odbioru. Nie zaliczać ticketów na podstawie tego, że stary plan ma checkbox „done”.
3. Podczas LAB1 zmodyfikować README w ramach ticketu L1-002, aby opisywał faktyczny stan GUI.
4. Wymagać, by Codex przy uruchomieniu ticketu zapoznał się z `docs/engineering/working-agreement.md`.
