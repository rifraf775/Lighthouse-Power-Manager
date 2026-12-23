# Historia zmian

[English](../../CHANGELOG.md)

## 0.4 Alpha — 2026-12-23
- Lokalna konfiguracja stacji, ścisła walidacja i opcjonalny skan ogłoszeń BLE.
- Zachowany działający protokół v0.3; indywidualne stany, limit operacji BLE,
  rotacja logów oraz blokada instancji użytkownika.
- Osobne skrypty instalacji, aktywacji autostartu i usunięcia zadania;
  brak automatycznej migracji.
- 25 testów jednostkowych offline, akceptacja na Windows oraz usunięcie zadania
  i reinstalacja zakończone sukcesem.
- Udokumentowany rzeczywisty timeout i automatyczne odzyskanie połączenia stacji.
- Paczka publiczna: dokumentacja EN/PL, licencja MIT i credits. Kod wykonawczy i
  trzy skrypty PowerShell są identyczne z testowanym kandydatem.
- Znane ograniczenie ergonomii: błędna wartość kończy konfigurator. Uruchom go
  ponownie; ponawianie pytań to propozycja kolejnego wydania.

## 0.3 Alpha — 2026-12-22 (prywatny prototyp)
- Indywidualne potwierdzenia stacji, ponawianie i odnawianie timera.
- Normalne działanie sprawdzone na tym samym sprzęcie referencyjnym.
- Launcher w tle i zadanie po logowaniu z ograniczonymi uprawnieniami.
- Niejednoznaczne wcześniejsze próby wymuszonego zatrzymania; brak gwarancji fail-safe.
