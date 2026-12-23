# Protokół BLE — tylko Lighthouse 1.0

[English](../BLE_PROTOCOL.md)

Materiał społeczności: https://github.com/risa2000/lhctrl/blob/master/PROTOCOL.md

v0.4 zachowuje charakterystykę z v0.3:
UUID `0000cb01-0000-1000-8000-00805f9b34fb`, długość komendy 20 bajtów.
Pozycje 0–1: komenda; 2–3: timer big-endian; 4–7: potwierdzony indywidualny
ID little-endian; 8–19: zerowe wypełnienie.

| Operacja | Początek komendy | Wymagany prefiks odpowiedzi |
|---|---|---|
| Wybudzenie / odnowienie | 12 02 01 2C | 00 12 01 2C |
| Żądanie uśpienia | 12 01 00 00 | 00 12 00 3C |

Jest to odtworzenie zachowania działającego prototypu, nie oficjalne API.
Odpowiedź jest dowodem potwierdzenia komendy, nie pomiarem fizycznego stanu.
Adres MAC nie jest ID stacji. Syntetyczny przykład: zweryfikowany ID 01020304
przyjmuje formę 04 03 02 01 w komendzie. Domyślny ID z samych FF jest celowo
odrzucany: w prototypie nie odnawiał stacji niezawodnie i nie identyfikuje
konkretnego sprzętu. Brak żądań flashowania lub parowania. Zapis komend
dotyczy skonfigurowanych adresów; prawidłowa identyfikacja należy do operatora.
