# Informacje o zależnościach

[English](../../THIRD_PARTY_NOTICES.md)

Repozytorium zawiera kod projektu, dokumentację i wykaz wersji zależności, nie
zawiera cudzych plików binarnych, sterowników HTC ani firmware. pip pobiera
pakiety objęte odrębnymi licencjami. Licencja MIT projektu nie zmienia ich
licencji ani licencji zewnętrznych materiałów. Sprawdź informacje licencyjne
zainstalowanych pakietów i projektów źródłowych.

| Komponent | Źródło | Cel |
|---|---|---|
| Python | https://www.python.org/ | Środowisko (referencja 3.13.17 x64) |
| Bleak | https://github.com/hbldh/bleak | Klient BLE (3.1.0) |
| psutil | https://github.com/giampaolo/psutil | Monitorowanie procesów (7.2.2) |
| PyWinRT | https://github.com/pywinrt/pywinrt | Windows Runtime i interfejsy Bluetooth |
| typing_extensions | https://github.com/python/typing_extensions | Zależność typowania |

Dokładne wersje w `requirements-windows-reference.txt`. Jest to zapis wersji,
nie manifest z hashami. Nie dołączamy instalatora binarnego. Taka przyszła
dystrybucja wymaga osobnej weryfikacji licencji i praw redystrybucji.

Materiały społeczności o protokole (bez kopiowania ich kodu do paczki):
- https://github.com/risa2000/lhctrl/blob/master/PROTOCOL.md
- https://github.com/nairol/LighthouseRedox

Skrypty korzystają z Windows ScheduledTasks oraz działającego zadania v0.3 autora.
Protokół nie jest oficjalnie wspieranym API producenta. Nazwy HTC VIVE, Lighthouse,
SteamVR i Windows służą wyłącznie identyfikacji kompatybilności.
