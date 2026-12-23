# Changelog

[Polski](docs/pl/CHANGELOG.md)

## 0.4 Alpha — 2026-12-23
- Local station configuration, strict validation and optional advertisement-only BLE scan.
- Preserved the working v0.3 command protocol; per-station state and bounded BLE
  transaction target, log rotation, and per-user runtime locking.
- Separate install, enable-autostart and task-removal scripts; no automatic migration.
- 25 offline unit tests passed; Windows hardware acceptance and task removal/reinstall passed.
- Recorded real timeout and automatic recovery of one station.
- Public source packaging: English/Polish documentation, MIT license and credits.
  Runtime code and all three PowerShell scripts are unchanged from the tested candidate.
- Known usability limitation: invalid wizard inputs end setup; run it again.
  Input re-prompting is a future improvement.

## 0.3 Alpha — 2026-12-22 (private prototype)
- Per-station acknowledgements, retries and timed wake renewal.
- Normal operations exercised on the same Windows 11 reference hardware.
- Background launcher and limited-rights logon task.
- Unexpected-stop sleep behavior mixed; no guaranteed fail-safe.
