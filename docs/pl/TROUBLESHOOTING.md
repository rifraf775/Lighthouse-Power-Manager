# Rozwiązywanie problemów — v0.4 Alpha

[English](../TROUBLESHOOTING.md)

| Objaw | Co sprawdzić |
|---|---|
| PowerShell blokuje skrypty | Get-ExecutionPolicy -List; instrukcja opisuje RemoteSigned dla bieżącej sesji i sprawdzonych skryptów, jeśli polityka grupowa pozwala. Nie osłabiaj globalnych zabezpieczeń. |
| Instalator odmawia nadpisania folderu | To celowe; wykonaj usunięcie zadania i kopię zgodnie z INSTALL.md. Przenoś niepełną instalację dopiero po sprawdzeniu procesów. |
| Kreator odrzuca MAC/ID lub brak config.json | Sprawdź prawdziwy adres MAC z dwukropkami i cztery bajty z pojedynczymi spacjami lub potwierdzony ID z ośmiu cyfr hex. Po błędzie ponów kreator; zapis następuje po walidacji i YES. |
| config.json już istnieje | Kreator odmawia nadpisania. Zrób lokalną kopię, ostrożnie edytuj JSON lub zmień jego nazwę i ponów konfigurację. manager.py --check nie wysyła komend. |
| Nie znaleziono stacji | Zasilanie, adapter BLE, sterownik, antena jeśli wymagana, ustawienia Bluetooth i zweryfikowane identyfikatory. Nie wysyłaj komend do cudzych stacji. |
| Reaguje jedna stacja / timeout | Mapowanie MAC ↔ indywidualny ID, GATT i zasięg. Sprawdź log ponowień: nominalnie 10 s plus planowanie/komunikacja. Synchronizacja kablowa jest niezależna. |
| Stacje nie zasypiają | Zamknij wszystkie sesje VR, sprawdź vrserver.exe i SLEEP_ACK, potem fizyczne uśpienie. Po cyklu zewnętrznego zasilania stacji w spoczynku zrestartuj manager bezpiecznie w razie potrzeby. |
| Stacje zasypiają podczas VR | Bezpiecznie zakończ sesję, sprawdź detekcję, refresh, błędy, zasięg, ID i konkurujące managery. Nie używaj niestabilnego śledzenia. |
| Powiadomienia o nowych urządzeniach Bluetooth | Na sprzęcie referencyjnym nie trzeba było parować stacji. Nie akceptuj nieznanych żądań parowania. Opcjonalne ustawienie alertów przychodzących połączeń dotyczy powiadomień globalnie; w razie potrzeby przywróć. |
| Ostrzeżenie o starym sterowniku Link Boxa | Manager korzysta ze sprawnego, osobnego BLE do sterowania zasilaniem. Nie naprawia sterownika ani nie zastępuje Link Boxa. |
| Brak obrazu przy działającym śledzeniu | Zasilanie stacji nie steruje obrazem gogli. Oddzielnie diagnozuj kabel, GPU, routing i compositor. |
| Brak logu w tle | Status zadania, ścieżki venv pythonw/launcher, katalog roboczy, uprawnienia i konto. Start przy logowaniu, nie przy rejestracji. |
| Dwa procesy pythonw | Sprawdź relację rodzic–dziecko i zgodność linii poleceń. Na komputerze referencyjnym to przekierowanie venv i interpreter. |
| Inna instancja / konflikt managerów | Zamknij VR bezpiecznie i zatrzymaj niepotrzebne managery. Nie usuwaj blokady pracującego procesu. |
| Odmowa dostępu przy przenoszeniu instalacji | Zatrzymaj zadanie i ręczne managery, zamknij podgląd logów, terminale i Eksplorator korzystające z folderu. Sprawdź linie poleceń. Po usunięciu autostartu w razie potrzeby zrestartuj komputer. Nie wymuszaj usuwania. |

Przed publicznym zgłoszeniem zamaskuj MAC, ID stacji, nazwę konta, SID, hosta,
prywatne ścieżki, numery seryjne i inne dane osobowe. Podaj kompilację OS,
model/sterownik adaptera, wersję SteamVR/firmware i managera, kroki, zanonimizowane
prefiksy ACK i czas. Nie publikuj surowego config.json.
