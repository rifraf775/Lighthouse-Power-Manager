# Installation, configuration, test and removal (Windows 11)

[Polski](pl/INSTALL.md) · [Home](../README.md)

## 1. Prepare

Install Python 3.13 x64 with the Windows `py` launcher and pip. Verify SteamVR and
the owned first-generation stations work for tracking. Ensure the PC has working
BLE/GATT (onboard or a compatible USB adapter; the latter is untested). Do not
disable Memory Integrity, driver signing or antivirus. No HTC Link Box driver
repair is necessary for this separate power-control path.

Extract the source archive to a fresh folder. Close VR and verify physical
standby before changing power controllers. Review the included PowerShell scripts.
Use your intended interactive Windows account. Registration permissions may vary.
Some acceptance checks were done from elevated PowerShell; least-privilege setup
on other systems is not yet independently verified. The registered task runs
with limited rights.

If PowerShell reports that scripts are disabled, inspect:

```powershell
Get-ExecutionPolicy -List
```

If MachinePolicy and UserPolicy are both Undefined, and you have reviewed the
trusted scripts, you can choose a temporary policy for that session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

It ends when that PowerShell session closes. If an organizational policy prohibits
execution, respect it; do not bypass it. If Windows marks the downloaded archive
or extracted script as internet-origin, a reviewed and individually trusted script
may need to be unblocked. Do not recursively unblock arbitrary files or use Bypass.
See [Microsoft execution policy guidance](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_execution_policies).

## 2. Install

From the extracted source folder:

```powershell
.\install.ps1
$root = Join-Path $env:LOCALAPPDATA 'LighthousePM-v04'
Set-Location -LiteralPath $root
$python = Join-Path $root '.venv\Scripts\python.exe'
```

Run subsequent commands only if installation succeeds. It creates a separate
virtual environment, installs the reference dependency versions using pip, and
runs pip check. It neither starts the program nor changes any existing task.
The tested Windows installation used cached packages; new hosts need network
access to download dependencies. Version pins have no hashes. An existing
destination is refused, and failed installs may leave partial files; do not
blindly delete or overwrite them.

## 3. Configure your owned Lighthouse 1.0 stations

You need a confirmed mapping of **BLE MAC address ↔ individual station ID**.
They are different values. If you lack a known mapping, you may scan BLE
advertisements only, without pairing or GATT writes:

```powershell
& $python .\configure.py --scan
```

Verify each device belongs to you and is a 1.0 base station; a name or MAC alone
does not establish version, ownership or ID. Refer to your known working mapping
or confirmed SteamVR device information and [protocol notes](BLE_PROTOCOL.md).
Do not guess a station ID or use defaults/broadcast commands. If you cannot verify
the mapping, stop setup and ask for help with redacted details.

```powershell
& $python .\configure.py
```

Enter 1 or 2, then for each station: a local label (e.g. Lighthouse A), the actual
BLE MAC using colon separators, and its actual four command-order hex bytes with
single spaces (or confirmed eight-hex-digit ID, optionally prefixed LHB-).
For an illustration only, a confirmed ID 01020304 corresponds to bytes
`04 03 02 01`. This is not a real station mapping. Type uppercase YES only after
checking the displayed mapping. Invalid input ends the wizard; restart it and
correct all inputs. The wizard does not overwrite existing config.json.

```powershell
& $python .\manager.py --check
```

Expected: Configuration valid, with the intended number of stations, and no BLE
commands sent. config.example.json has intentionally invalid placeholders.
Keep config.json local. Do not pair stations with Windows solely for this manager.

## 4. Avoid competing controllers / migrate from private v0.3

This section applies only if you have an existing power manager. With SteamVR
closed and stations in physical standby, stop any running foreground managers
gracefully (Ctrl+C), disable any competing power-control mechanism, and ensure no
other user controls the same stations. The installer never changes them.

For the historical v0.3 task only:

```powershell
Disable-ScheduledTask -TaskName 'Lighthouse Power Manager'
Stop-ScheduledTask -TaskName 'Lighthouse Power Manager'
Get-ScheduledTask -TaskName 'Lighthouse Power Manager' | Select-Object TaskName, State
```

Inspect process command lines. Do not terminate unrelated Python processes.
Also avoid competing native SteamVR base station power management for the same
stations; if it is working for you, there is no need to use this utility.

## 5. Supervised foreground acceptance (no headset wearer)

```powershell
& $python .\manager.py
```

1. With SteamVR closed, check SLEEP_ACK per station and observe actual standby.
2. Start SteamVR without wearing the headset. Verify WAKE_ACK, physical station
   operation and normal tracking in SteamVR.
3. Remain active long enough to observe at least two renewals per station, and
   longer than the initial 300-second wake lease.
4. Close SteamVR; verify each SLEEP_ACK and physical standby. Approximately 60 s
   was observed on our hardware; this is not a guaranteed timing.
5. Press Ctrl+C when both stations are asleep. Confirm clean exit and no
   unnecessary repeated commands.
6. If a station fails to wake or tracking is unstable, close VR safely and
   investigate before enabling autostart.

The log reports acknowledgement, not independently measured motor state.
No headset wearer during intrusive tests.

## 6. Enable optional autostart

After successful foreground testing and closing that manager:

```powershell
.\enable-autostart.ps1 -ForegroundTestPassed
Get-ScheduledTask -TaskName 'Lighthouse Power Manager*' |
    Select-Object TaskName, State
```

The new task name includes the current user's SID. It uses pythonw, interactive
logon, limited rights, IgnoreNew, three restart attempts one minute apart and
unlimited task execution time. It starts at next logon, not immediately.
Save work and log in again or reboot. Observe the stations and check:

```powershell
Get-ScheduledTask -TaskName 'Lighthouse Power Manager*' |
    Select-Object TaskName, State
Get-Content "$env:LOCALAPPDATA\LighthousePM-v04\logs\manager.log" -Tail 25
```

Use -Wait on Get-Content for live viewing; Ctrl+C then stops only log viewing.
Run a complete wake/standby cycle with the task running. Two related pythonw
processes can be normal on Windows (venv redirector and interpreter).
The v0.4 per-user instance lock does not prevent other programs from controlling
the hardware.

## 7. Remove or reinstall

Close SteamVR, wait for physical standby and stop all manually started managers.
Close live log viewers/terminals in the installation directory. If desired,
preview task removal:

```powershell
.\uninstall.ps1 -WhatIf
.\uninstall.ps1
Get-ScheduledTask -TaskName 'Lighthouse Power Manager*' |
    Select-Object TaskName, State
Get-CimInstance Win32_Process |
    Where-Object { $_.Name -match '^pythonw?\.exe$' -and
        $_.CommandLine -like '*LighthousePM-v04*' } |
    Select-Object ProcessId, ParentProcessId, CommandLine
```

The uninstaller disables, stops and unregisters **only** the current user's
v0.4 task. It preserves the source, venv, configuration and logs. Stopping a task
can terminate it abruptly; confirm standby first. No task is not proof that a
manually started instance is stopped. If the last command lists a manager,
identify and close its own terminal. Do not kill all Python processes.

For a clean reinstall, after verifying no processes still use the folder,
move out of it and rename it as a backup:

```powershell
Set-Location -LiteralPath $env:LOCALAPPDATA
$backup = "LighthousePM-v04-backup-$(Get-Date -Format 'yyyyMMdd-HHmmss')"
Rename-Item -LiteralPath '.\LighthousePM-v04' -NewName $backup -ErrorAction Stop
```

If access is denied, stop open managers or viewers and close Explorer windows
using the directory. Reboot if necessary; verify no task or instance restarts
before trying again. Do not force deletion or change ACLs. If you have already
removed the folder, skip renaming. The backup contains private identifiers:
never publish it. Reinstall from the clean source archive; recreate/verify
configuration, foreground test and enable autostart again. After a backup is no
longer wanted you may remove that exact backup manually. The separate
LighthousePM-lock directory can remain harmlessly.

For rollback to the private v0.3 prototype on the reference host only, with VR
closed, v0.4 stopped/unregistered and hardware in standby:

```powershell
Enable-ScheduledTask -TaskName 'Lighthouse Power Manager'
Start-ScheduledTask -TaskName 'Lighthouse Power Manager'
```

Confirm the task actually points to your original manager before using it.
No global notification, driver or Windows security changes are made by these
scripts.
