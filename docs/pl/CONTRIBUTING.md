# Współpraca i raportowanie kompatybilności

[English](../CONTRIBUTING.md)

Zapraszamy do testów społeczności. Zacznij od zadeklarowanego zakresu i testuj
tylko własny sprzęt. Nie zakładaj, że Lighthouse 2.0 używa tego protokołu.
Nie wysyłaj komend eksperymentalnych/broadcast. Zamknij VR podczas inwazyjnych
prób zasilania; nikt nie powinien mieć założonych gogli.

## Zgłoś swoją konfigurację

W publicznym Issue opisz powtarzalny błąd lub wynik kompatybilności:
- wersja managera, wynik instalacji i konfiguracji;
- gogle, potwierdzona generacja i liczba stacji, firmware i tryb synchronizacji;
- edycja/kompilacja Windows, typ/model/sterownik BLE, wersje SteamVR i Python;
- wyniki WAKE, co najmniej dwóch odnowień, STOP, fizycznego uśpienia i autostartu
  (jeśli sprawdzono);
- błąd/odzyskanie z zanonimizowanych logów, rozróżnienie ACK i fizycznego stanu;
- oczekiwany i zaobserwowany wynik oraz kroki. Zaznacz pola nieprzetestowane.

Nie publikuj MAC, numerów seryjnych/ID stacji, nazwy konta/SID, hosta,
prywatnych ścieżek, config.json, kopii zapasowych, prywatnych logów ani
niezanonimizowanych zrzutów. Bez tokenów i danych osobowych. Używaj minimalnych
przykładów syntetycznych.

## Rozwój

```bash
python3 -m unittest discover -s tests -v
```

Testy offline korzystają ze standardowego Pythona (3.12+ dla tego przebiegu);
rzeczywisty silnik działa tylko w Windows, referencyjny Python 3.13.
Testy jednostkowe nie wymagają BLE. Dodaj testy regresji przy zmianach i wyjaśnij,
czy potrzebna jest fizyczna weryfikacja Windows. Zmiany protokołu, detekcji,
timerów, transportu lub skryptów zadań wymagają nowej nadzorowanej akceptacji,
aby deklarować ich potwierdzenie sprzętowe.

Nie commituj prywatnej konfiguracji. Zachowaj informacje licencyjne.
Kolejna planowana poprawka ergonomii to ponawianie konkretnego pytania po
błędzie kreatora; nie poprawiaj automatycznie MAC/ID i nie wysyłaj niepotwierdzonych
komend.
