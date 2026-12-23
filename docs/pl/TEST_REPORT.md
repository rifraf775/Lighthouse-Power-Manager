# Raport testów — 23 grudnia 2026

[English](../TEST_REPORT.md)

**Wynik:** v0.4 Alpha zaliczyła akceptację na jednym referencyjnym komputerze
z Windows 11, HTC VIVE pierwszej generacji i dwiema stacjami Lighthouse 1.0
zsynchronizowanymi kablem. To nie jest certyfikacja wszystkich konfiguracji
ani gwarancja bezpieczeństwa. Kod wykonawczy i trzy skrypty PowerShell pozostają
identyczne z testowanym kandydatem.

## Środowisko i dowody

- Windows 11, Python 3.13.17 x64, Bleak 3.1.0, psutil 7.2.2; wersje WinRT i
  zależności pośrednich w requirements-windows-reference.txt.
- HTC VIVE pierwszej generacji, dwie stacje Lighthouse 1.0, kablowa synchronizacja
  optyczna; komendy zasilania przez sprawny wbudowany Bluetooth komputera.
- Dokładna kompilacja Windows, chipset/sterownik BLE, wersje SteamVR i firmware
  nie zostały zapisane w dowodach akceptacyjnych. Część czynności wykonano z
  podwyższonymi uprawnieniami PowerShell; samo zadanie ma RunLevel Limited.
- Źródło: obserwacje operatora i zrzuty logów ze znacznikami czasu oraz wyniki
  testów offline. Poniżej zanonimizowane podsumowania, nie surowe logi.

## Testy offline

25/25 zaliczonych w środowisku Linux (Python 3.12.16) i na Debianie autora.
Testy nie komunikują się z fizycznym BLE. Pierwotny wynik: TEST_RESULTS.txt;
ponowna weryfikacja publicznego kodu: TEST_RESULTS_PUBLIC.txt (katalog docs).

| Obszar | Zakres |
|---|---|
| Konfiguracja | Poprawna, brak, błąd, duplikaty/znaczniki, kolejność bajtów ID |
| Protokół | Dokładne 20 bajtów WAKE/SLEEP i prefiksy ACK |
| Silnik | Start w spoczynku, start VR, refresh, stop, ponowienia, shutdown, przerwanie i nieznany stan |
| Transport | Symulowany zapis/odczyt, ochrona przed nieaktualnym SLEEP, błąd połączenia |
| CLI | Walidacja offline bez zależności wykonawczych |

## Windows — rzeczywisty sprzęt

| Scenariusz | Wynik i obserwacje |
|---|---|
| Instalacja, wersje pakietów | PASS; pip check bez konfliktów; pakiety z cache |
| Walidacja konfiguracji | PASS; odrzucony MAC z dodatkowym minusem, brak zapisu; poprawne mapowanie przyjęte |
| Start w spoczynku | PASS; oba SLEEP_ACK i fizyczne uśpienie |
| Włączenie VR | PASS; operator potwierdził wykrycie/wybudzenie; ACK po ok. 3,15/5,84 s od wykrycia podczas pierwszego cyklu |
| Odnowienia | PASS; WAKE i cztery odnowienia na stację, co ok. 122–125 s, aktywność ponad 300 s |
| Wyłączenie VR | PASS; oba SLEEP_ACK, fizyczne uśpienie po około 60 s |
| Ctrl+C w spoczynku | PASS; poprawne zakończenie bez powtarzania potwierdzonych SLEEP |
| Autostart i logi | PASS; po restarcie nowe zadanie Running, stare Disabled |
| Cykl w tle | PASS; start/WAKE/stop/SLEEP, operator potwierdził działanie |
| Rzeczywisty błąd BLE | PASS odzyskania, szczegóły poniżej |
| Usunięcie zadania | PASS; WhatIf wybrał tylko v0.4, zadanie usunięte, pythonw nie widoczne; zachowano starsze zadanie |
| Czysta reinstalacja | PASS po ręcznym uprzątnięciu katalogu; zależności, konfiguracja, test i ponowny autostart |
| Autostart po reinstalacji | PASS; v0.4 Running, oba SLEEP_ACK przy wyłączonym VR, operator potwierdził działanie |

Pierwsza próba zmiany nazwy starego katalogu zakończyła się odmową dostępu.
Operator zgłosił, że nie zamknął jednej instancji. Po restarcie i ręcznym
uprzątnięciu katalogu miejsce instalacji było wolne, a reinstalacja udana.
Przed usuwaniem plików trzeba sprawdzać również ręczne procesy. Skrypt usuwający
zadanie nie kasuje kodu, konfiguracji ani logów.

### Rzeczywisty przykład odzyskania po błędzie (druga instalacja)

| Czas lokalny | Zanonimizowane zdarzenie |
|---|---|
| 14:08:11.505 | SteamVR STARTED |
| 14:08:14.800 | Stacja A: potwierdzenie WAKE |
| 14:08:30.461 | Stacja B: WAKE ERROR — TimeoutError |
| 14:08:30.462 | Stacja B: SLEEP_ACK → ERROR |
| 14:08:42.461 | Stacja B: potwierdzenie WAKE; ERROR → AWAKE_ACK |
| 14:10:17.826 | Stacja A: potwierdzenie odnowienia WAKE |
| 14:10:47.681 | Stacja B: potwierdzenie odnowienia WAKE |
| 14:10:57.731 | SteamVR STOPPED |
| 14:10:59.835 / 14:11:01.703 | A / B: SLEEP_ACK |

Od zarejestrowania błędu do potwierdzenia minęło około 12 s: 10 s zaplanowanego
ponowienia i czas planowania/komunikacji BLE. W trakcie natychmiastowego ponowienia B
nie wysłano dodatkowej komendy do A. Przyczyna timeoutu pozostaje nieustalona.
Log potwierdza komendy, nie mierzy bezpośrednio stanu mechanicznego.

### Próbki zużycia pamięci

Windows Get-Process WorkingSet64 / 1 MiB, zaokrąglone wyniki:
| Próbka | Proces venv (MiB) | Interpreter Pythona (MiB) | Suma (MiB) |
|---|---:|---:|---:|
| Pierwsza próbka w tle | 3,47 | 26,16 | 29,63 |
| Kolejna | 2,53 | 20,44 | 22,97 |
| Kolejna | 2,42 | 19,58 | 22,00 |
| Po cyklu VR w tle | 2,38 | 19,74 | 22,12 |

Sprawdzono relację rodzic–dziecko procesów oraz zgodne linie poleceń launchera.
Suma może podwójnie liczyć strony współdzielone; nie oznacza unikalnej pamięci
fizycznej ani szczytowego RAM. CPU i pomiary długoterminowe pozostają otwarte.

## Otwarte testy i ograniczenia

- Inne kompilacje Windows, chipsety/adaptery BLE (w tym USB), pojedyncza stacja,
  inne gogle i Lighthouse 2.0 nie mają potwierdzenia sprzętowego.
- Długotrwałe obciążenie, CPU/szczyt RAM, rotacja logów pod obciążeniem,
  rzeczywiste wykluczenie duplikatu instancji, awaria i automatyczny restart,
  suspend/resume PC, wymuszone zatrzymanie, odłączenie zasilania stacji podczas
  spoczynku oraz celowe odłączenie stacji nie są potwierdzone.
- Restart w spoczynku i rzeczywisty sporadyczny timeout zaliczono; nie dowodzą
  odporności na wszystkie awarie. Wcześniejsze próby wymuszonego stopu v0.3
  dawały różne wyniki.
- Ścieżka powrotu zachowuje v0.3, lecz ponownego uruchomienia v0.3 nie testowano
  podczas końcowej akceptacji. Sprawdzono usunięcie zadania i reinstalację v0.4.
- Podczas inwazyjnych testów nikt nie nosi gogli. Zakończ VR przy awarii śledzenia.
