# Wersja przenośna Windows

## Goal

Zbudować jeden plik `17821_APO-Studio.exe` do uruchomienia bez osobnej
instalacji Pythona i zależności.

## Course requirements

`docs/requirements/lab-06.md`, wersja wykonywalna z punktu 2.

## Constraints

Wersja Windows x64, aktualny kod aplikacji i zależności z `uv.lock`.
Narzędzie do pakowania jest zależnością procesu budowania.

## Current state

Aplikacja startuje z `app/main.py` lub poleceniem `uv run apo`. Qt
i OpenCV dostarczają natywne biblioteki potrzebne do GUI i obsługi obrazów.

## Design

PyInstaller pakuje aplikację i zależności jako pojedynczy EXE okienkowy.
Skrypt PowerShell używa wersji PyInstallera określonej przy wywołaniu.

## Implementation steps

1. Dodać skrypt budowania.
2. Wytworzyć `../../dist/17821_APO-Studio.exe`.
3. Uruchomić kopię pliku samodzielnie poza katalogiem źródeł i sprawdzić GUI.

## Tests and verification

Start z oddzielnego katalogu z oczyszczoną ścieżką Pythona.
Sprawdzenie plików Qt i OpenCV w obrazie oraz próba na obrazie w GUI.

## Progress

- [x] Skrypt budowania.
- [x] Artefakt EXE.
- [x] Weryfikacja.

## Decisions / deviations

Dystrybucja ma postać jednego pliku i uruchamia się bez konsoli.

## Result

`../../dist/17821_APO-Studio.exe` to jeden plik PE x64 z podsystemem okienkowym.
Na Windows 11 skopiowano sam EXE do oddzielnego katalogu i uruchomiono
go bez ścieżek Pythona w środowisku testowym. W oknach aplikacji otwarto
BMP, TIFF, PNG i JPEG. Pełny pytest źródeł zaliczył 328 testów.
