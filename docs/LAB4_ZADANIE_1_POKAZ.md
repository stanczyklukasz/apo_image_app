# LAB4 zadanie 1. Pomiar cech obiektu binarnego

## Pokaz dla prowadzącej

1. Uruchom aplikację poleceniem `uv run apo`. W launcherze kliknij **Otwórz** i wybierz [dwukropek.png](../resources/lab4/dwukropek.png).
2. W oknie obrazu wybierz **Analiza kształtu → Cechy obiektu…** (w układzie LAB użyj **LAB 4**). Zostaw polaryzację **Jasny na ciemnym tle**. Przy wyborze **Cała maska** obie kropki są podświetlone. Porównaj pole **512 px²**, obwód **128 px** i moment `m00 = 512`. Cztery współczynniki są u góry tabeli, a momenty poniżej.
3. Przełącz na **Obiekt 1** albo **Obiekt 2**. Podświetli się jedna kropka. Pole zmieni się na **256 px²**, obwód na **64 px**, a `aspectRatio`, `extent` i `solidity` na **1**. Każda kropka jest kwadratem 16 × 16 px.
4. Otwórz [wykrzyknik.png](../resources/lab4/wykrzyknik.png) i uruchom tę samą akcję. Przy **Cała maska** oczekuj **744 px²** i **172 px**. Belka 12 × 50 px i kropka 12 × 12 px są dwiema składowymi. Możesz pokazać każdą osobno.
5. Zaznacz **Cała maska**, kliknij **Zapisz CSV…** i zapisz raport. W Excelu wybierz **Dane → Z tekstu/CSV**. Ustaw kodowanie **UTF-8 (65001)** oraz separator **średnik**. Gdy współczynniki są rozpoznane jako tekst, w ustawieniach typu danych wybierz **Liczba dziesiętna** i ustawienia regionalne **Polski (Polska)**. Porównaj kolumny `pole_px2`, `obwod_px` i `m00` z tabelą w aplikacji. Nagłówek i jeden wiersz raportu zawierają źródło, wybór, polaryzację i wszystkie wyniki. [Instrukcja importu CSV firmy Microsoft](https://support.microsoft.com/en-us/excel/get-started/import-or-export-text-txt-or-csv-files)

## Wyniki kontrolne

Wszystkie obrazy to jednokanałowe maski 128 × 128 px z białym obiektem na czarnym tle. Poniższe wyniki dotyczą całej maski. Przy jednej składowej okno pokazuje od razu **Obiekt 1**.

| Plik | Składowe | Pole [px²] | Obwód [px] |
|---|---:|---:|---:|
| [dwukropek.png](../resources/lab4/dwukropek.png) | 2 | 512 | 128 |
| [wykrzyknik.png](../resources/lab4/wykrzyknik.png) | 2 | 744 | 172 |
| [prostokat.png](../resources/lab4/prostokat.png) | 1 | 512 | 96 |
| [gwiazdka.png](../resources/lab4/gwiazdka.png) | 1 | 2991 | 448 |
| [przecinek.png](../resources/lab4/przecinek.png) | 1 | 469 | 118 |
| [srednik.png](../resources/lab4/srednik.png) | 2 | 665 | 174 |

| Cecha | Cały dwukropek | Jedna kropka |
|---|---:|---:|
| `aspectRatio` | 0,285714286 | 1 |
| `extent` | 0,571428571 | 1 |
| `solidity` | 0,571428571 | 1 |
| `equivalentDiameter` [px] | 25,53 | 18,05 |

## Co wyjaśnić przy wyniku

- **Momenty.** OpenCV liczy momenty zwykłe, centralne i znormalizowane do rzędu 3. Każdy zaznaczony piksel ma wagę 1, więc `m00` to pole. `m10/m00` i `m01/m00` opisują współrzędne środka.
- **Pole i obwód.** Pole to liczba pikseli obiektu. Obwód to suma długości odsłoniętych boków ich jednostkowych kwadratów. Dotyczy też obrzeży otworów i obiektów na brzegu obrazu. Każda kropka dwukropka wnosi obwód 4 × 16 = 64 px.
- **Współczynniki.** `aspectRatio` to szerokość przez wysokość prostokąta ograniczającego. `extent` to pole obiektu przez pole tego prostokąta, a `solidity` przez pole wypukłej otoczki. Obie kropki mają wspólną otoczkę 16 × 56 px, która obejmuje przerwę między nimi. `equivalentDiameter` to średnica koła o polu równym polu znaku.

[Instrukcja LAB4, zadanie 1](Lab4_APOZ2026_2027.pdf#page=1) · [W3, pomiary obiektów](lectures/AlgorytmyPO-Z-2026_2027_3z4_W3seg_anal_grabcut_impating.pdf#page=9)
