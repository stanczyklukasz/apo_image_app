# APO Studio w Dockerze

Kontener uruchamia aplikację na komputerze z Dockerem. Okna APO Studio są dostępne w przeglądarce przez noVNC, również w Safari na iPhonie i iPadzie.

## Uruchomienie na komputerze

Wymagany jest Docker Desktop albo Docker Engine z Compose. W katalogu projektu uruchom:

```sh
docker compose up -d --build
```

Otwórz [APO Studio w przeglądarce](http://127.0.0.1:6080/vnc.html?autoconnect=1&resize=scale). Na Macu użyj tego samego polecenia w Docker Desktop.

## iPhone lub iPad w tej samej sieci Wi-Fi

Uruchom kontener na komputerze w tej samej sieci co urządzenie. Ustaw `APO_BIND_ADDRESS` na `0.0.0.0` i wybierz hasło sesji z ośmiu liter ASCII lub cyfr. Ten tryb korzysta z nieszyfrowanego HTTP w zaufanej sieci lokalnej.

W PowerShell:

```powershell
$env:APO_BIND_ADDRESS = '0.0.0.0'
$env:APO_VNC_PASSWORD = Read-Host 'Hasło sesji (8 liter ASCII lub cyfr)'
docker compose up -d --build
```

Na macOS lub Linuksie:

```bash
export APO_BIND_ADDRESS=0.0.0.0
printf 'Hasło sesji (8 liter ASCII lub cyfr): '
read -rs APO_VNC_PASSWORD
printf '\n'
export APO_VNC_PASSWORD
docker compose up -d --build
```

Na iPhonie lub iPadzie otwórz w Safari adres `http://IP_KOMPUTERA:6080/vnc.html?autoconnect=1&resize=scale` i wpisz hasło sesji. Zastąp `IP_KOMPUTERA` adresem IPv4 komputera z Dockerem widocznym w tej sieci. Na telefonie wygodniej pracować poziomo.

## Obrazy i wyniki

- **Przykłady** są dostępne w oknie otwierania pliku w katalogu `/opt/apo/resources`.
- **Własny obraz** skopiuj z komputera do kontenera poleceniem `docker compose cp ./obraz.png apo:/shared/obraz.png`. W oknie aplikacji otwórz plik `/shared/obraz.png`.
- **Wynik** zapisz w aplikacji do `/shared/wynik.png`, a potem pobierz poleceniem `docker compose cp apo:/shared/wynik.png ./wynik.png`.
- **Zakończenie sesji** wykonasz poleceniem `docker compose down`. Pliki w `/shared` zostają w woluminie Dockera i są dostępne po następnym uruchomieniu.
