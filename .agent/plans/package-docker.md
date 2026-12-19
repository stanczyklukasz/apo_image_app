# APO Studio w Dockerze z widokiem w przeglądarce

## Goal

Uruchomić istniejącą aplikację przez Docker Compose i udostępnić jej okna
w przeglądarce, również użytkownikowi iPhone'a albo iPada.

## Course requirements

`docs/requirements/lab-06.md`, pkt 2 określa przekazanie kodu,
wersji wykonywalnej i dokumentacji. Wariant Docker jest dodatkowym
sposobem uruchomienia.

## Constraints

Zachować okna PySide6 i algorytmy zgodne z DEC-10. Użyć zależności
Pythona z `uv.lock`. Port domyślnie działa lokalnie. Dostęp w sieci
lokalnej wymaga podania hasła sesji.

## Current state

Aplikacja startuje poleceniem `uv run apo`. Dotychczasowy pakiet Windows
jest budowany przez `scripts/build-exe.ps1`.

## Design

Dockerfile instaluje aplikację i sesję X11 (TigerVNC, Openbox, noVNC).
Compose udostępnia port HTTP/WebSocket i montuje wolumin roboczy
w `/shared`. Obrazy demonstracyjne są w `/opt/apo/resources`.

## Implementation steps

1. Przygotować obraz, uruchomienie sesji graficznej i konfigurację Compose.
2. Opisać start lokalny, dostęp z urządzenia w sieci i przekazywanie plików.
3. Zbudować obraz i sprawdzić start, połączenie noVNC i odczyt próbki.

## Tests and verification

Konfiguracja Compose, budowa obrazu, odpowiedź HTTP i WebSocket noVNC,
okno APO na serwerze X oraz próba na przykładowym obrazie.

## Progress

- [x] Dockerfile i Compose.
- [x] Instrukcja użytkownika.
- [x] Próba uruchomienia.

## Decisions / deviations

Urządzenie mobilne łączy się przeglądarką z hostem uruchamiającym kontener.
Obrazy użytkownika i wyniki przechodzą przez wolumin i `docker compose cp`.
Docker Desktop na stanowisku testowym odrzucił udostępnienie folderu Windows.

## Result

Obraz zbudowano i uruchomiono na lokalnym Docker Desktop (Linux amd64).
Edge wyświetlił okno APO Studio przez noVNC. Przeszedł test odpowiedzi
HTTP i WebSocket zarówno lokalnie, jak i z wymaganym hasłem. Qt w kontenerze
otworzyło BMP, TIFF, PNG i JPEG. Otsu utworzyło maskę zapisaną i odczytaną
z woluminu. Pełny zestaw źródeł zaliczył 330 testów. Ruff i Pyright
zgłaszają wcześniej występujące problemy w repozytorium.

Dostęp przez Safari na fizycznym iPhonie oraz budowa na Macu z Apple Silicon
pozostają do sprawdzenia na tych urządzeniach.
