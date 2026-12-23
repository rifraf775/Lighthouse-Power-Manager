# Instalacja, konfiguracja, test i usuwanie (Windows 11)

[English](../INSTALL.md) · [Strona główna](../../START_HERE_PL.md)

## 1. Przygotowanie

Zainstaluj Python 3.13 x64 z launcherem Windows `py` i pip. Sprawdź działanie
SteamVR i śledzenia własnych stacji pierwszej generacji. Komputer musi mieć
sprawny BLE/GATT (wbudowany albo zgodny adapter USB; ten drugi nie jest jeszcze
przetestowany). Nie wyłączaj integralności pamięci, sprawdzania podpisów
sterowników ani antywirusa. Nie musisz naprawiać sterownika Bluetooth Link Boxa,
aby korzystać z tej niezależnej ścieżki zarządzania zasilaniem.

Rozpakuj archiwum źródłowe do nowego folderu. Zamknij VR i sprawdź rzeczywiste
uśpienie stacji przed zmianą managera. Przejrzyj skrypty PowerShell. Pracuj na
docelowym koncie interaktywnym Windows. Uprawnienia do rejestracji zadania mogą
się różnić. Część testów wykonano z podwyższonymi uprawnieniami; instalacja bez
administratora na innych komputerach pozostaje do sprawdzenia. Zadanie działa
z ograniczonymi uprawnieniami.

Jeżeli PowerShell blokuje wykonywanie skryptów, sprawdź:

```powershell
Get-ExecutionPolicy -List
```

Jeżeli MachinePolicy i UserPolicy mają wartość Undefined, a zawartość zaufanych
skryptów została sprawdzona, można tymczasowo ustawić:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Ustawienie znika po zamknięciu sesji. Szanuj politykę organizacji; nie obchodź
jej. Jeśli system oznaczył rozpakowany skrypt jako pobrany z internetu, po
sprawdzeniu treści może być potrzebne odblokowanie pojedynczego zaufanego pliku.
Nie odblokowuj hurtowo przypadkowych plików ani nie używaj Bypass.
[Dokumentacja Microsoft](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_execution_policies).

## 2. Instalacja

W rozpakowanym katalogu projektu:

```powershell
.\install.ps1
$root = Join-Path $env:LOCALAPPDATA 'LighthousePM-v04'
Set-Location -LiteralPath $root
$python = Join-Path $root '.venv\Scripts\python.exe'
```

Kolejne kroki wykonuj tylko po pomyślnym zakończeniu instalacji. Skrypt tworzy
osobne środowisko wirtualne, instaluje referencyjne wersje zależności przez pip
i sprawdza ich spójność. Nie uruchamia silnika i nie modyfikuje zadań.
Testy użyły pakietów z cache; na nowym komputerze potrzebny jest dostęp do
repozytorium pakietów. Wersje nie są zabezpieczone hashami. Instalator odmawia
nadpisania istniejącego katalogu; po błędzie mogą pozostać częściowe pliki.
Nie usuwaj ani nie nadpisuj ich bez sprawdzenia.

## 3. Konfiguracja własnych stacji Lighthouse 1.0

Potrzebne jest potwierdzone mapowanie **adres MAC BLE ↔ indywidualny ID stacji**.
Są to różne wartości. Możesz wykonać opcjonalny skan ogłoszeń BLE (bez parowania
i zapisu GATT):

```powershell
& $python .\configure.py --scan
```

Potwierdź własność i generację sprzętu; sam adres lub nazwa nie świadczą
o generacji ani ID. Użyj znanego działającego mapowania albo zweryfikowanych
informacji o urządzeniu w SteamVR. Zobacz [protokół](BLE_PROTOCOL.md).
Nie zgaduj identyfikatora i nie używaj wartości domyślnych/broadcast. Jeśli nie
możesz potwierdzić mapowania, zatrzymaj konfigurację i poproś o pomoc, bez
publikowania prywatnych danych.

```powershell
& $python .\configure.py
```

Wpisz 1 lub 2, a następnie nazwę lokalną każdej stacji (np. Lighthouse A),
jej rzeczywisty MAC BLE z dwukropkami i cztery rzeczywiste bajty hex w
kolejności komendy, oddzielone pojedynczymi spacjami (alternatywnie sprawdzone
osiem cyfr hex ID, opcjonalnie z prefiksem LHB-). Przykład wyłącznie
ilustracyjny: ID 01020304 daje bajty `04 03 02 01`, to nie jest rzeczywista
konfiguracja stacji. Sprawdź wyświetlone mapowanie i dopiero wtedy wpisz YES
wielkimi literami. Błędne dane kończą kreator; uruchom go ponownie.
Kreator nie nadpisuje istniejącego config.json.

```powershell
& $python .\manager.py --check
```

Oczekiwany komunikat: Configuration valid, właściwa liczba stacji i brak komend
BLE. config.example.json ma celowo nieprawidłowe znaczniki. config.json pozostaje
lokalnie. Nie paruj stacji z Windowsem tylko na potrzeby managera.

## 4. Unikaj konkurujących managerów / migracja z prywatnej v0.3

Ten krok dotyczy jedynie istniejącej instalacji zarządzającej zasilaniem.
Zamknij SteamVR, poczekaj na rzeczywiste uśpienie stacji, zakończ ręczne
instancje przez Ctrl+C i wyłącz konkurencyjne mechanizmy. Inny użytkownik
nie powinien kontrolować tych samych stacji. Instalator niczego sam nie zmienia.

Tylko dla historycznego zadania v0.3:

```powershell
Disable-ScheduledTask -TaskName 'Lighthouse Power Manager'
Stop-ScheduledTask -TaskName 'Lighthouse Power Manager'
Get-ScheduledTask -TaskName 'Lighthouse Power Manager' | Select-Object TaskName, State
```

Sprawdź linie poleceń procesów; nie kończ przypadkowych procesów Python.
Nie łącz z aktywnym wbudowanym zarządzaniem zasilaniem SteamVR dla tych samych
stacji. Jeśli oryginalny mechanizm działa, to narzędzie nie jest potrzebne.

## 5. Nadzorowany test ręczny (bez osoby w goglach)

```powershell
& $python .\manager.py
```

1. Przy zamkniętym SteamVR potwierdź SLEEP_ACK i rzeczywiste uśpienie każdej stacji.
2. Uruchom SteamVR bez zakładania gogli. Sprawdź WAKE_ACK, działanie fizyczne i
   normalne wykrywanie/śledzenie w SteamVR.
3. Pozostaw SteamVR aktywny aż zobaczysz co najmniej dwa odnowienia każdej stacji
   i przekroczysz początkowy limit 300 sekund.
4. Zamknij SteamVR, zweryfikuj SLEEP_ACK i fizyczne uśpienie. Na naszym sprzęcie
   trwało ok. 60 s; nie jest to gwarantowany czas.
5. Po uśpieniu obu stacji Ctrl+C. Sprawdź poprawne zakończenie bez zbędnych komend.
6. Jeśli stacja się nie wybudza lub śledzenie jest niestabilne, bezpiecznie zakończ
   VR i wyjaśnij problem przed ustawieniem autostartu.

Log potwierdza komendę, a nie mierzy bezpośrednio stanu silników.
Podczas testów nikt nie powinien mieć założonych gogli.

## 6. Opcjonalny autostart

Po udanym teście i zamknięciu instancji ręcznej:

```powershell
.\enable-autostart.ps1 -ForegroundTestPassed
Get-ScheduledTask -TaskName 'Lighthouse Power Manager*' |
    Select-Object TaskName, State
```

Nazwa nowego zadania zawiera SID bieżącego użytkownika. Używa pythonw, logowania
interaktywnego z ograniczonymi uprawnieniami, IgnoreNew, trzech prób restartu
co minutę i braku limitu działania zadania. Start następuje przy następnym
logowaniu, nie od razu. Zapisz pracę i zaloguj się ponownie lub zrestartuj PC.
Obserwuj stacje i sprawdź:

```powershell
Get-ScheduledTask -TaskName 'Lighthouse Power Manager*' |
    Select-Object TaskName, State
Get-Content "$env:LOCALAPPDATA\LighthousePM-v04\logs\manager.log" -Tail 25
```

Dodaj -Wait do Get-Content dla podglądu na żywo; Ctrl+C zakończy wtedy jedynie
odczyt logu. Wykonaj pełny cykl pracy przy działającym zadaniu.
Dwa powiązane procesy pythonw mogą być normalne (przekierowanie venv i interpreter).
Blokada użytkownika dotyczy v0.4, a nie innych managerów.

## 7. Usuwanie i reinstalacja

Zamknij SteamVR, poczekaj na fizyczne uśpienie stacji, zamknij ręczne managery.
Zakończ podgląd logów i zamknij terminale w katalogu instalacji.
Możesz najpierw zasymulować usuwanie zadania:

```powershell
.\uninstall.ps1 -WhatIf
.\uninstall.ps1
Get-ScheduledTask -TaskName 'Lighthouse Power Manager*' |
    Select-Object TaskName, State
Get-CimInstance Win32_Process |
    Where-Object { $_.Name -match '^pythonw?\.exe$' -and
        $_.CommandLine -like '*LighthousePM-v04*' } |
    Select-Object ProcessId, ParentProcessId, CommandLine
```

Deinstalator wyłącza, zatrzymuje i wyrejestrowuje **tylko** zadanie v0.4
bieżącego użytkownika. Zachowuje kod, venv, konfigurację i logi. Zatrzymanie
zadania może gwałtownie przerwać proces; wcześniej sprawdź uśpienie.
Brak zadania nie gwarantuje zatrzymania ręcznej instancji. Jeżeli ostatnie
polecenie pokazuje managera, znajdź jego terminal i zamknij go. Nie zabijaj
wszystkich procesów Python.

W przypadku czystej reinstalacji, po sprawdzeniu procesów, wyjdź z katalogu
i przenieś go pod nazwę kopii:

```powershell
Set-Location -LiteralPath $env:LOCALAPPDATA
$backup = "LighthousePM-v04-backup-$(Get-Date -Format 'yyyyMMdd-HHmmss')"
Rename-Item -LiteralPath '.\LighthousePM-v04' -NewName $backup -ErrorAction Stop
```

Przy odmowie dostępu zamknij pozostałe managery, podgląd logów i okna Eksploratora
korzystające z katalogu. W razie potrzeby zrestartuj komputer i potwierdź, że
manager nie uruchamia się ponownie. Nie wymuszaj usuwania ani nie zmieniaj ACL.
Jeśli katalog już usunięto, pomiń zmianę nazwy. Kopia zawiera prywatne dane:
nie publikuj jej. Zainstaluj ponownie z czystego archiwum, odtwórz i sprawdź
konfigurację, wykonaj test ręczny i ponownie ustaw autostart. Zbędną kopię
możesz później usunąć ręcznie. Osobny katalog LighthousePM-lock może pozostać.

Powrót do prywatnego prototypu v0.3 wyłącznie na komputerze, na którym już działał,
przy zamkniętym VR, wyłączonej/usuniętej v0.4 i uśpionych stacjach:

```powershell
Enable-ScheduledTask -TaskName 'Lighthouse Power Manager'
Start-ScheduledTask -TaskName 'Lighthouse Power Manager'
```

Sprawdź wcześniej, czy zadanie rzeczywiście prowadzi do starego managera.
Skrypty nie zmieniają globalnych powiadomień, sterowników ani zabezpieczeń Windows.
