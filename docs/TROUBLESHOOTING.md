# Troubleshooting — v0.4 Alpha

[Polski](pl/TROUBLESHOOTING.md)

| Symptom | First checks |
|---|---|
| PowerShell says script execution is disabled | Inspect Get-ExecutionPolicy -List; see installation guide for reviewed scripts and session-scoped RemoteSigned when no group policy prohibits it. Do not weaken global security. |
| Installer refuses existing directory | It will not overwrite. Complete removal/backup steps in INSTALL.md. Move a partial install out only after verifying no process uses it. |
| Configurator rejects MAC/ID or config.json is missing | Verify actual MAC with colons and actual four bytes separated by single spaces or confirmed eight-hex-digit ID. Restart wizard if input malformed; it saves only after validation and YES. |
| Config.json already exists | The wizard refuses to overwrite. Back up desired settings locally; edit the JSON carefully or rename it out of the way before configuring again. Then run manager.py --check; this does not send commands. |
| No stations discovered | Check power, BLE adapter, driver, antenna if applicable, Windows Bluetooth, and verified identities. Do not address unrelated stations. |
| One station reacts / timeout | Confirm MAC ↔ individual ID, GATT response and range. Check retry log; a failed command is retried after a nominal 10 s plus scheduling/transport. Wired tracking sync is separate. |
| Stations stay awake | Close every SteamVR session; verify vrserver.exe stopped and check SLEEP_ACK then physical standby. After external station power cycling during idle, restart manager safely if needed. |
| Stations fall asleep in VR | End the session safely; investigate process detection, renewal, errors, range, correct IDs and competing controllers. Do not continue with unstable tracking. |
| Windows shows new Bluetooth device notifications | On the reference setup no pairing was needed. Do not approve unknown pairing requests. If desired, inspect the optional Windows setting for alerts on incoming Bluetooth connections; it affects notifications globally. Restore if undesired. |
| Legacy Link Box driver warning | This tool uses a separate working BLE adapter for power control. It does not repair the driver or replace the Link Box. |
| Headset has no image but tracking works | Power control does not control the headset image. Investigate GPU/display cable/routing and compositor separately. |
| No background log | Inspect task state, actual venv pythonw/launcher paths, working directory, permissions and user account. Task starts at logon, not registration. |
| Two pythonw processes | Check parent-child relationship and matching launcher command lines. A venv redirector plus interpreter was observed on the reference installation. |
| Another instance / competing manager | Close VR safely and stop unwanted controllers. Do not disable or delete the instance-lock file while running. |
| Access denied moving install directory | Stop task and foreground manager(s); close live log viewers, terminals and Explorer using that directory. Check process command lines. Reboot if needed after removing autostart. Do not force deletion. |

Before posting a public issue, mask MAC addresses, station IDs, account names,
SID, hostname, absolute personal paths, serials and personal details. Report
OS build, adapter model/driver, SteamVR/firmware versions, manager version,
steps, redacted ACK prefixes and timestamps. Never post raw config.json.
