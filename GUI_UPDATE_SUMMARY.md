# APO Studio — aktualizacja dokumentacji GUI, 2026-11-20

**TYLKO DOKUMENTACJA / PLAN.** Nie zmieniono kodu `.py`, oryginalnych PDF-ów ani treści „O programie”.

## Nowe zaakceptowane ustalenia

- **UX-02:** mały `LauncherWindow` i lista dokumentów, osobne natywne okna systemowe `ImageWindow`, niezależne niemodalne okna histogramu/LUT/operacji `ToolWindow`; centralny `WindowManager` tylko do sterowania oknami.
- Porównanie/układ siatki = rozmieszczenie okien systemowych, nie QSplitter/dock/zakładki w jednym monolicie. Opcjonalny, wyłączalny wspólny zoom/pan.
- Widok każdego obrazu: Fit (domyślny), 100%, fullscreen, +/−, dowolna skala, Ctrl+wheel, zwykłe wheel przewija; dark mode, standardowe Qt.
- **ABOUT-01:** tytuł i treść dialogu „O programie” są niezmienne. SHA-256 tekstu: `ad9a82b46430cc762761ae6f2f48929494879ce71e7e5e227fbd718d330acb0a`.
- Pierwszeństwo mają PDF-y, ręczny histogram i polityka OpenCV bez zmian. MDI może pozostać do czasu przeprowadzenia bezpiecznej migracji — LAB1 gate nie zależy od jakościowego extra GUI.

## Zmiany w backlogu

- Poprzednio 76 → teraz **81 ticketów**; wszystkie 76 historycznych ID zachowane.
- `UX-001` przedefiniowano z `QSplitter/single/grid` na układanie i synchronizację niezależnych okien.
- `GUI-000` — zabezpiecz nienaruszalny dialog, `GUI-001` — WindowManager, `GUI-002` — launcher, `GUI-003` — ImageWindow, `GUI-004` — modeless tools.
- Nowe tickety są `NOT_STARTED`, dokumenty nie oznaczają zmian w kodzie.

## Gdzie czytać

1. `CHECKPOINT.md`
2. `AGENTS.md` (tylko pełne repo)
3. `docs/architecture/adr/0005-launcher-native-windows.md`
4. `docs/design/ux-ui-spec.md`
5. `docs/engineering/about-dialog-immutable.md`
6. `docs/engineering/gui-migration-checklist.md`
7. `backlog/backlog.csv` i `docs/engineering/codex-handoff.md`

## Zakres bezpieczeństwa

Pełne repo jest kopią poprzedniego checkpointu z odświeżonymi dokumentami. Materiały źródłowe PDF pozostają niezmienione, a pliki Python są dokładnie takie same jak w checkpointcie wejściowym. Codex powinien odczytać checkpoint przed kolejnym ticketem.
