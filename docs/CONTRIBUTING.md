# Contributing and compatibility reports

[Polski](pl/CONTRIBUTING.md)

Community testing is welcome. Start with the stated hardware scope and test
only your own equipment. Do not assume Lighthouse 2.0 uses this protocol.
Do not send exploratory/broadcast commands. Close VR before power-management
experiments; no headset wearer.

## Report your configuration

Use public issues for reproducible bugs or compatibility results. Include:
- Manager version and whether installation/configuration passed.
- Headset and explicitly confirmed station generation, count, firmware and sync mode.
- Windows edition/build, BLE adapter type/model/driver, SteamVR and Python version.
- Result for wake, two or more renewals, stop, physical sleep, autostart (if tested).
- Observed error/recovery with sanitized logs; distinguish ACK from actual station state.
- Expected vs observed result and steps. Mark untested fields as such.

Do not include MAC addresses, station serial/ID, account/SID, host, personal paths,
config.json, backups, logs with private data or unredacted screenshots. No tokens
or personal data. Use minimal synthetic examples.

## Development

```bash
python3 -m unittest discover -s tests -v
```

Offline tests use standard Python (3.12+ for this workflow); real runtime is
Windows-only with reference Python 3.13. No BLE hardware required for the
unit tests. Add regression tests for changes and explain whether they need
physical Windows testing. Changes to protocol, process detection, timers,
transport or task scripts require new supervised acceptance evidence before
claiming a hardware pass.

Keep private/live config outside commits. Preserve license notices.
The next planned usability improvement is re-prompting on invalid wizard input;
do not silently correct MAC/ID values or perform unconfirmed writes.
