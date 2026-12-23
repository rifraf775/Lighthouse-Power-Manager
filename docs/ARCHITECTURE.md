# Architecture (v0.4 Alpha)

[Polski](pl/ARCHITECTURE.md)

```mermaid
flowchart TD
    T[Optional scheduled task] --> L[launcher.py / logging]
    L --> M[manager.py]
    C[Validated local config.json] --> M
    M --> P[SteamVR process check]
    M --> S[Per-station acknowledged state]
    S --> B[Sequential BLE transactions]
    B --> A[Owned Lighthouse 1.0 stations]
```

Dependencies are psutil (process enumeration) and Bleak (Windows WinRT).
The launcher runs the manager in-process and uses standard logging with 2 MiB rotation
and three backups (around 8 MiB nominal log footprint; brief overhead is possible).
No telemetry. No cloud runtime requirement. Lock is per user and v0.4 only.
Configuration refuses placeholders, duplicates, missing fields and the default ID;
it accepts one or two stations because only that scale is supported by the configuration; two stations were tested.

| Constant | Value |
|---|---|
| Wake lease | 300 s |
| Renewal interval | 120 s |
| Retry interval | 10 s |
| Poll interval | 2 s nominal |
| BLE connect timeout | 15 s |
| BLE transaction timeout | 25 s target |
| Sleep response timer | 60 s, observed |

The engine uses monotonic time, resets scheduling on detected session transitions,
and keeps independent command states. Unavailable process enumeration suppresses
writes. An inaccessible individual process may not be identified; process-name
detection is not a SteamVR lifecycle API. Rechecking before each write reduces
but cannot eliminate races. Sequential BLE I/O can delay other stations and detection.
Transaction cancellation is best-effort; one real BLE timeout recovered, but cancellation and WinRT cleanup under other failures require validation.
An acknowledged standby request is not motor verification, and the station can
become active after external power cycling. No periodic repeat standby is issued
once ACKed in a continuously idle session; restart the manager after a power cycle
with VR closed if the station stays awake. Forced process termination or PC power loss
can leave a station awake; earlier v0.3 results were mixed. No guarantee of fail-safe.
