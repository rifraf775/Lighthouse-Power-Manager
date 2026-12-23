# Architektura (v0.4 Alpha)

[English](../ARCHITECTURE.md)

```mermaid
flowchart TD
    T[Opcjonalne zadanie po logowaniu] --> L[launcher.py / logowanie]
    L --> M[manager.py]
    C[Zweryfikowany lokalny config.json] --> M
    M --> P[Wykrywanie procesu SteamVR]
    M --> S[Stan potwierdzeń każdej stacji]
    S --> B[Sekwencyjne operacje BLE]
    B --> A[Własne stacje Lighthouse 1.0]
```

Zależności: psutil (procesy) i Bleak (Windows WinRT). Launcher uruchamia
manager w tym samym procesie interpretera, ustawia logowanie z rotacją 2 MiB
i trzema kopiami (ok. 8 MiB nominalnie, możliwy chwilowy narzut).
Bez telemetrii i chmury podczas działania. Blokada dotyczy v0.4 jednego
użytkownika. Konfiguracja odrzuca znaczniki, duplikaty, brakujące pola i
domyślny ID; akceptuje jedną lub dwie stacje (dwie przetestowano sprzętowo).

| Parametr | Wartość |
|---|---|
| Timer WAKE | 300 s |
| Odnowienie | 120 s |
| Ponowienie | 10 s |
| Sprawdzanie procesu | nominalnie 2 s |
| Timeout połączenia BLE | 15 s |
| Limit operacji BLE | cel 25 s |
| Timer odpowiedzi SLEEP | 60 s, obserwowany |

Silnik korzysta z czasu monotonicznego, resetuje planowanie przy wykryciu
zmiany sesji i przechowuje niezależny stan potwierdzeń. Brak możliwości
odczytu listy procesów wstrzymuje komendy. Pojedynczy niedostępny proces może
pozostać niewykryty; wyszukiwanie nazwy nie jest API cyklu życia SteamVR.
Ponowne sprawdzenie przed zapisem ogranicza, ale nie likwiduje wyścigów.
Sekwencyjne operacje BLE mogą opóźniać inne stacje i detekcję.
Anulowanie operacji działa na zasadzie best effort; prawdziwy timeout
udało się odzyskać, lecz inne awarie i zachowanie cleanup WinRT wymagają testów.

Potwierdzenie SLEEP nie mierzy zatrzymania silnika. Stacja może się wybudzić
po zewnętrznym odłączeniu/przywróceniu zasilania. Po SLEEP_ACK brak cyklicznego
powtarzania standby w jednej sesji spoczynku; jeżeli stacja pozostaje aktywna
po cyklu zasilania, przy zamkniętym VR zrestartuj manager. Wymuszenie zamknięcia
procesu lub utrata zasilania PC mogą pozostawić stację aktywną. Wcześniejsze
wyniki v0.3 były różne. Brak gwarantowanego fail-safe.
