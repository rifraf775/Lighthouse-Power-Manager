# Lighthouse Power Manager

**v0.4 Alpha · 23 grudnia 2026 · Windows 11 · HTC VIVE (2016) / Lighthouse 1.0**

[English](README.md) | [Polski](START_HERE_PL.md)

Niezależny, lekki i lokalny manager zasilania stacji bazowych pierwszej generacji
HTC VIVE przez Bluetooth Low Energy (BLE). Powstał, aby nadal korzystać ze
starszego sprzętu VR, gdy zarządzanie zasilaniem przez Bluetooth Link Boxa nie
działa w Windows 11. Używa sprawnego adaptera BLE w komputerze, zamiast naprawiać
lub zastępować sterownik HTC.

### Funkcje

- Wykrywanie procesu SteamVR `vrserver.exe` i wysyłanie poleceń wybudzenia/uśpienia.
- Odnawianie 300-sekundowego timera aktywności co nominalnie 120 sekund.
- Niezależna obsługa potwierdzeń i ponowień dla każdej stacji.
- Opcjonalny autostart w tle po logowaniu użytkownika, z ograniczonymi uprawnieniami.
- Lokalna konfiguracja, rotacja logów i blokada instancji dla użytkownika.
- Bez konta w chmurze, telemetrii, modyfikacji sterowników i wyłączania integralności
  pamięci. Instalacja pobiera zależności Pythona.

### Kompatybilność

| Konfiguracja | Status |
|---|---|
| HTC VIVE pierwszej generacji (2016), dwie stacje Lighthouse 1.0, synchronizacja kablowa, Windows 11 i wbudowane BLE PC | Test akceptacyjny zaliczony na jednym komputerze |
| Pojedyncza stacja Lighthouse 1.0 | Obsługiwana przez konfigurator; test sprzętowy otwarty |
| Lighthouse 2.0, inne gogle, adaptery USB BLE i inne konfiguracje Windows | Niezweryfikowane |
| Linux | Wyłącznie testy jednostkowe offline; silnik tylko dla Windows |

Program nie naprawia obrazu, śledzenia, firmware ani wydajności gier. Potwierdzenie
komendy **nie jest** bezpośrednim pomiarem stanu silników. Wersja Alpha: używaj
wyłącznie własnych, zweryfikowanych urządzeń i jednego managera. Przerwij VR, jeśli
śledzenie stanie się niestabilne.

### Wymagania

- Windows 11, SteamVR i działający zestaw VR.
- Sprawny Bluetooth LE/GATT i odpowiedni sterownik; podłącz antenę, jeśli wymaga
  jej adapter. Zgodny adapter USB BLE może być alternatywą, lecz nie został przetestowany.
- Python 3.13 x64, launcher `py` i pip (wersja referencyjna: 3.13.17).
- Jedna lub dwie własne stacje Lighthouse 1.0 i prawidłowy adres BLE oraz indywidualny
  czterobajtowy identyfikator komendy każdej stacji.
- Internet podczas instalowania zależności; działanie lokalne.

### Instalacja

Rozpakuj archiwum i przeczytaj [pełną instrukcję](docs/pl/INSTALL.md).
Sprawdź treść skryptów, zanim je wykonasz:

```powershell
.\install.ps1
$root = Join-Path $env:LOCALAPPDATA 'LighthousePM-v04'
Set-Location -LiteralPath $root
$python = Join-Path $root '.venv\Scripts\python.exe'
& $python .\configure.py
& $python .\manager.py --check
```

Instalator nie nadpisuje istniejącego katalogu. Jeśli polityka PowerShell blokuje
skrypt, zajrzyj do instrukcji. Walidacja konfiguracji nie wysyła komend Bluetooth.
Przeprowadź nadzorowane testy sprzętowe przed aktywacją autostartu. Nie publikuj
`config.json`, identyfikatorów stacji ani surowych logów.

### Wyniki testów

25 testów jednostkowych offline zakończonych sukcesem. Na referencyjnym komputerze
z Windows 11 zaliczono czystą instalację, konfigurację, fizyczne wybudzanie i uśpienie,
odnawianie timera poza początkowym limitem, odzyskanie po rzeczywistym timeout BLE,
autostart po restarcie, usunięcie zadania i czystą reinstalację.
Zmierzona suma working set procesów: **22–30 MiB** (próbki, nie gwarantowane maksimum
ani unikalna pamięć fizyczna). Szczegóły i otwarte testy w [raporcie](docs/pl/TEST_REPORT.md).

### Dokumentacja

- [Instalacja, konfiguracja i usuwanie](docs/pl/INSTALL.md)
- [Architektura](docs/pl/ARCHITECTURE.md)
- [Protokół BLE](docs/pl/BLE_PROTOCOL.md)
- [Raport testów](docs/pl/TEST_REPORT.md)
- [Rozwiązywanie problemów](docs/pl/TROUBLESHOOTING.md)
- [Historia zmian](docs/pl/CHANGELOG.md)
- [Informacje o wydaniu](docs/pl/RELEASE_NOTES.md)
- [Credits](docs/CREDITS.md)
- [Zależności zewnętrzne](docs/pl/THIRD_PARTY_NOTICES.md)
- [Współpraca i zgłaszanie kompatybilności](docs/pl/CONTRIBUTING.md)

### Licencja i niezależność

[MIT](docs/LICENSE.txt). Prywatny projekt społecznościowy Piotra Danielewicza
(rifraf775), rozwijany przy wsparciu ChatGPT (OpenAI). Nie jest oficjalnym produktem
HTC, Valve ani Microsoft i nie jest przez te firmy wspierany. Nazwy służą jedynie
identyfikacji kompatybilności.
