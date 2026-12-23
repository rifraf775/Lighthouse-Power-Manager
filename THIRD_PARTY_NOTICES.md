# Third-party notices

[Polski](docs/pl/THIRD_PARTY_NOTICES.md)

This repository contains project source, documentation and dependency version
references, not third-party binaries, HTC drivers or firmware. pip fetches
separately licensed packages. The project's MIT license does not relicense those
dependencies or external research. Refer to each installed distribution's actual
license information and upstream notices.

| Component | Reference | Purpose |
|---|---|---|
| Python | https://www.python.org/ | Runtime (reference 3.13.17 x64) |
| Bleak | https://github.com/hbldh/bleak | BLE client (3.1.0) |
| psutil | https://github.com/giampaolo/psutil | Process monitoring (7.2.2) |
| PyWinRT | https://github.com/pywinrt/pywinrt | Windows runtime and Bluetooth bindings |
| typing_extensions | https://github.com/python/typing_extensions | Transitive typing support |

Exact package versions: `requirements-windows-reference.txt`. The reference is
a version snapshot, not a hash-locked supply-chain manifest. No executable
installer is bundled. A future binary distribution requires its own license and
redistribution review.

Community protocol references (not bundled source):
- https://github.com/risa2000/lhctrl/blob/master/PROTOCOL.md
- https://github.com/nairol/LighthouseRedox

PowerShell task scripts use Windows ScheduledTasks interfaces and the author's
working v0.3 task design. The protocol is not a supported vendor API.
HTC VIVE, Lighthouse, SteamVR and Windows are used solely to identify compatibility.
