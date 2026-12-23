# v0.4-alpha — first public release

[Polski](pl/RELEASE_NOTES.md)

23 December 2026 — Lightweight local power management for original HTC VIVE
(2016) and Lighthouse 1.0 on Windows 11.

- Wake, renew and sleep your owned stations automatically with SteamVR.
- Explicit individual station configuration and no driver/security changes.
- Optional background autostart, rotating local logs and per-station retry.
- Tested on one PC with two Lighthouse 1.0 stations; 25 offline tests passed.
- Real BLE timeout recovered on retry; reboot and clean reinstall verified.
- Observed working-set sum 22–30 MiB (not peak or unique RAM).
- Source release, MIT license; English and Polish instructions.
- USB BLE, Lighthouse 2.0 and other setups remain unvalidated.
- Alpha: use supervised tests before enabling autostart. ACK is not proof of motor state.

See [installation](INSTALL.md), [test report](TEST_REPORT.md) and [credits](CREDITS.md).
