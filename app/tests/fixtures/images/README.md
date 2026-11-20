# Własne obrazy testowe LAB 1

Wszystkie pliki PNG wygenerowano algorytmicznie przez `scripts/generate_lab1_images.py`.

| Obraz | Co sprawdza | Oczekiwane właściwości |
|---|---|---|
| `bimodalny.png` | Progowanie i segmentację jasności | Dwa dominujące piki koło 42 i 211, głęboka dolina |
| `zawężony_zakres.png` | Rozciąganie i equalizację | Tylko intensywności 80–174, rozciąganie auto daje min=0/max=255 |
| `pełny_zakres.png` | Histogram i negację | Każdy poziom od 0 do 255 pojawia się dokładnie 144 razy |
| `kanały_rgb.png` | Kolorową LUT i wykres | RGB z różnymi rozkładami kanałów, α nie występuje |
| `kanały_rgba.png` | Cztery niezależne histogramy | R/G/B/A w osobnych oknach; alfa ma 96 pikseli na każdy poziom 0..255 |

Przykładowe kryteria: na `bimodalny.png` próg 128 powinien rozdzielić ciemną i jasną część; na `pełny_zakres.png` histogram ma 256 równych słupków; negacja zamienia p=0 na 255, p=255 na 0.
