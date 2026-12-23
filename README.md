# Lighthouse Power Manager

**v0.4 Alpha · 23 December 2026 · Windows 11 · HTC VIVE (2016) / Lighthouse 1.0**

[English](README.md) | [Polski](START_HERE_PL.md)

An independent, lightweight, local Bluetooth Low Energy (BLE) power manager for
first-generation HTC VIVE base stations. Designed to keep existing VR hardware
useful when the legacy Link Box Bluetooth power-management path does not work
with Windows 11. It uses a separate, functioning PC BLE adapter rather than
repairing or replacing the HTC driver.

### What it does

- Detects SteamVR's `vrserver.exe` process and sends wake/standby requests.
- Renews a 300-second wake lease at a nominal 120-second interval.
- Maintains independent acknowledgement and retry state for each station.
- Runs in the background at user logon via an optional, limited-rights task.
- Uses a local configuration, rotating logs and a per-user instance lock.
- Does not require a cloud account, telemetry, driver changes or disabling
  Memory Integrity. Installation downloads Python dependencies.

### Compatibility

| Configuration | Status |
|---|---|
| Original HTC VIVE (2016), two Lighthouse 1.0 stations, wired station sync, Windows 11 and onboard PC BLE | Hardware acceptance passed on one reference PC |
| Single Lighthouse 1.0 | Accepted by configuration; hardware test pending |
| Lighthouse 2.0, other headsets, USB BLE adapters and other Windows configurations | Not validated |
| Linux | Offline unit tests only; runtime is Windows-only |

This does not fix display, tracking, firmware or virtual reality application
performance. A command acknowledgement is **not** direct motor-state verification.
Alpha software: use only on your own confirmed devices, without a second power
controller. Stop VR if tracking becomes unstable.

### Requirements

- Windows 11 with SteamVR and an already functioning VR setup.
- Working Windows BLE/GATT adapter and appropriate driver; attach the antenna if
  your adapter requires one. A compatible USB BLE adapter is a possible
  alternative, not yet verified here.
- Python 3.13 x64 with the `py` launcher and pip (reference: 3.13.17).
- One or two owned Lighthouse 1.0 stations and the correct BLE address and
  individual four-byte command ID for each.
- Internet access during dependency installation; runtime works locally.

### Install

Download/extract the source archive and follow the complete
[installation guide](docs/INSTALL.md). Review scripts before executing them:

```powershell
.\install.ps1
$root = Join-Path $env:LOCALAPPDATA 'LighthousePM-v04'
Set-Location -LiteralPath $root
$python = Join-Path $root '.venv\Scripts\python.exe'
& $python .\configure.py
& $python .\manager.py --check
```

The installer refuses to overwrite an existing installation. If script execution
is blocked, see the guide. Configuration validation does not send BLE commands.
Run supervised hardware tests before enabling autostart. Never upload
`config.json`, actual station identifiers or unsanitized logs.

### Test evidence

25 offline unit tests passed. On the reference Windows PC: clean installation,
configuration, physical wake/standby, repeated renewal beyond the original lease,
real BLE timeout recovery, background operation after reboot, task removal and
clean reinstall all passed. Observed total process working set: **22–30 MiB**.
These are snapshots, not a maximum or a measure of unique physical RAM.
See the [test report](docs/TEST_REPORT.md) for remaining scenarios.

### Documentation

- [Installation, configuration and removal](docs/INSTALL.md)
- [Architecture](docs/ARCHITECTURE.md)
- [BLE protocol](docs/BLE_PROTOCOL.md)
- [Test report](docs/TEST_REPORT.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Changelog](CHANGELOG.md)
- [Release notes](docs/RELEASE_NOTES.md)
- [Credits](docs/CREDITS.md)
- [Third-party notices](THIRD_PARTY_NOTICES.md)
- [Contributing and reporting compatibility](docs/CONTRIBUTING.md)

### License and independence

[MIT](docs/LICENSE.txt). Private community project by Piotr Danielewicz (rifraf775),
with AI-assisted development by ChatGPT (OpenAI). Not affiliated with, endorsed by,
or an official product of HTC, Valve or Microsoft. Product names identify
compatibility only.
