# Plan migracji dokumentacji istniejącego `feat_apo1`

Ten pakiet nie usuwa historii i istniejącego kodu. **Uwaga na UX-02:** plan dużego okna single/compare/grid/QSplitter/dock jest zastąpiony docelowym modelem launcher + niezależne systemowe okna. Bez względu na migrację nie wolno zmienić dialogu „O programie”. Jednak w starej bazie są materiały, które **nie mogą być normatywnymi wymaganiami dla kolejnych ticketów**:

- `docs/requirements/lab-02.md` ... `lab-06.md` — szkice po wykładach, zastępowane nowymi specyfikacjami z PDF.
- `docs/requirements/menu_items.md` — zachować prawdziwy stan MDI w audycie, lecz docelowe menu jest zdefiniowane dla launchera i osobnych okien. `UX-001` to układanie okien Windows, nie QSplitter.
- `.agent/plans/lab-01-male-kroki.md` — historyczna lista pracy i MDI, nie źródło decyzji o docelowym GUI.
- `.agent/plans/open-image-without-cv2.md` — historyczna rozważana ścieżka; **teraz OpenCV można użyć do dekodowania plików**.
- Istniejący `README.md` w bazie wspomina zakomentowane „Okno”; opis realnej implementacji trzeba aktualizować przy konkretnych PR.

## Zalecenie

1. Wprowadzić nowe dokumenty i zaznaczyć stare ExecPlans jako `SUPERSEDED` bez kasowania ich z Git.
2. `docs/requirements/traceability.md` oraz aktualny PDF to baza odbioru. Nie zaliczać ticketów na podstawie tego, że stary plan ma checkbox „done”.
3. Podczas LAB1 zmodyfikować README w ramach ticketu L1-002, aby opisywał faktyczny stan GUI.
4. Wymagać, by Codex przy uruchomieniu ticketu zapoznał się z `docs/engineering/working-agreement.md`.
5. Migracja GUI: `GUI-000` (About guard), `GUI-001` (manager), `GUI-002` (launcher), `GUI-003` (ImageWindow), `GUI-004` (tools), `UX-001` (układ i synchronizacja). Najpierw testy/regresja, dopiero potem dezaktywacja MDI; nie oznaczać GUI jako gotowego na podstawie samych dokumentów.
