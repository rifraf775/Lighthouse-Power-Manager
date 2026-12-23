# Test report — 23 December 2026

[Polski](pl/TEST_REPORT.md)

**Verdict:** v0.4 Alpha accepted on one reference Windows 11 desktop with
first-generation HTC VIVE and two wired-sync Lighthouse 1.0 stations. This is
not broad hardware certification or a safety guarantee. The public archive
retains the tested runtime source and three PowerShell scripts unchanged.

## Environment and evidence

- Windows 11, Python 3.13.17 x64, Bleak 3.1.0, psutil 7.2.2; WinRT and
  transitive versions in requirements-windows-reference.txt.
- Original HTC VIVE with two Lighthouse 1.0, wired optical-timing sync cable;
  power commands via the host's working onboard Bluetooth adapter.
- Exact Windows build, adapter chipset/driver, SteamVR and firmware versions
  were not recorded in the acceptance evidence. Some terminal operations
  used an administrator PowerShell; the task itself is configured as Limited.
- Source: operator's observations and timestamped console/log screenshots,
  plus offline unit test output. Below are sanitized summaries, not raw logs.

## Offline tests

25/25 passed in the Linux workspace (Python 3.12.16) and on the author's Debian
laptop. No BLE writes or live hardware in these unit tests. See TEST_RESULTS.txt
for the original workspace result; the log from final source re-verification
is in TEST_RESULTS_PUBLIC.txt.

| Area | Coverage |
|---|---|
| Configuration | Valid, missing, invalid, duplicate/placeholder rejection; ID byte order |
| Protocol | Exact 20-byte wake/sleep command and ACK prefixes |
| Engine | Idle/start/renewal/stop; per-station retry; active and idle shutdown; interruption; unknown detection |
| Transport | Mock write/read, stale sleep guard, simulated connection failure |
| CLI | Offline config validation without runtime dependencies |

## Windows acceptance, real hardware

| Scenario | Result and observations |
|---|---|
| Install, pinned package versions | PASS, pip check reported no broken requirements; cached packages |
| Configuration validation | PASS; invalid MAC with leading minus rejected, no config written; corrected mapping accepted |
| Idle startup | PASS; SLEEP_ACK for both and physical standby observed |
| Start VR | PASS; operator confirmed detection/physical wake; ACKs at ~3.15/5.84 s after detection in initial foreground cycle |
| Lease renewal | PASS; initial WAKE plus four renewals per station at ~122–125 s apart, both stations active beyond 300 s |
| End VR | PASS; both SLEEP_ACK, physical sleep observed at roughly 60 s |
| Idle Ctrl+C | PASS; clean exit, already acknowledged SLEEP commands not resent |
| Autostart and background log | PASS; new task Running after reboot, old task Disabled |
| Background full cycle | PASS; logged start/WAKE/stop/SLEEP, operator confirmed operation |
| Real BLE failure | PASS recovery, see below |
| Task removal | PASS; WhatIf selected only v0.4 task, removed task and observed no pythonw processes; old task retained |
| Clean reinstall | PASS after manual directory cleanup; repeated dependency install/configuration/foreground cycle and task registration |
| Autostart after reinstall | PASS; v0.4 Running, both SLEEP_ACK at idle; operator confirmed normal operation |

The first attempted rename of the old installation failed with access denied.
The operator reported an instance had not been closed. After reboot and manual
cleanup, the destination was absent and installation succeeded. This is why
manual processes and open files must be checked before directory removal.
The removal script does not delete code, configuration or logs.

### Actual recovery example (second installation)

| Local time | Sanitized event |
|---|---|
| 14:08:11.505 | SteamVR detected STARTED |
| 14:08:14.800 | Station A: WAKE acknowledged |
| 14:08:30.461 | Station B: WAKE ERROR — TimeoutError |
| 14:08:30.462 | Station B: SLEEP_ACK → ERROR |
| 14:08:42.461 | Station B: WAKE acknowledged; ERROR → AWAKE_ACK |
| 14:10:17.826 | Station A: WAKE renewal acknowledged |
| 14:10:47.681 | Station B: WAKE renewal acknowledged |
| 14:10:57.731 | SteamVR detected STOPPED |
| 14:10:59.835 / 14:11:01.703 | A / B: SLEEP_ACK |

Recovery from the recorded error to acknowledgement took about 12 seconds:
10-second configured retry delay plus scheduling and BLE transaction time.
No additional A command was sent during B's immediate retry. The original cause
of the timeout was not determined. The log proves command acknowledgements, not
direct mechanical measurements.

### Memory snapshots

Windows Get-Process WorkingSet64 / 1 MiB, rounded values:
| Snapshot | venv process (MiB) | Python interpreter (MiB) | Sum (MiB) |
|---|---:|---:|---:|
| Initial background observation | 3.47 | 26.16 | 29.63 |
| Later | 2.53 | 20.44 | 22.97 |
| Later | 2.42 | 19.58 | 22.00 |
| After background VR cycle | 2.38 | 19.74 | 22.12 |

Process parent-child relationship and matching launcher command lines were checked.
Sums can double-count shared pages, and do not establish unique physical memory
or maximum RAM. CPU and sustained-memory profiling remain open.

## Open tests and limitations

- Other Windows builds, chipsets, BLE adapters (including USB), single station,
  other headset models and Lighthouse 2.0 are not hardware-validated.
- Extended soak, CPU/peak memory, sustained log rotation, real duplicate-instance
  exclusion, crash/restart behavior, PC suspend/resume, forced termination,
  station-power-cycle during idle and deliberate station disconnection not certified.
- Reboot at idle and a real intermittent timeout passed; they do not establish
  fault tolerance in every case. Prior v0.3 forced-stop observations were mixed.
- Rollback path preserves v0.3; reactivation was not exercised during the final
  v0.4 acceptance. The uninstall/reinstall path was exercised.
- Advice: no headset wearer during intrusive power tests, stop VR if tracking fails.
