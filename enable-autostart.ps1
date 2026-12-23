# Explicit opt-in, only after a successful foreground hardware test.
[CmdletBinding()]
param([switch]$ForegroundTestPassed)
$ErrorActionPreference = 'Stop'
if (!$ForegroundTestPassed) { throw 'Run the foreground acceptance tests first; then pass -ForegroundTestPassed.' }
$root = $PSScriptRoot
$python = Join-Path $root '.venv\Scripts\python.exe'
$pythonw = Join-Path $root '.venv\Scripts\pythonw.exe'
if (!(Test-Path -LiteralPath $pythonw)) { throw 'Missing installed venv.' }
& $python (Join-Path $root 'manager.py') --check
if ($LASTEXITCODE -ne 0) { throw 'Configuration validation failed.' }
$legacy = Get-ScheduledTask -TaskName 'Lighthouse Power Manager' -ErrorAction SilentlyContinue
if ($legacy | Where-Object { $_.State -ne 'Disabled' }) {
    throw 'Original manager task is not disabled. Follow the migration guide first.'
}
$sid = [Security.Principal.WindowsIdentity]::GetCurrent().User.Value
$userId = [Security.Principal.WindowsIdentity]::GetCurrent().Name
$name = "Lighthouse Power Manager v04 $sid"
if (Get-ScheduledTask -TaskName $name -ErrorAction SilentlyContinue) {
    throw 'A v0.4 task already exists; refusing to overwrite.'
}
$action = New-ScheduledTaskAction -Execute $pythonw -Argument ('"' + (Join-Path $root 'launcher.py') + '"') -WorkingDirectory $root
$trigger = New-ScheduledTaskTrigger -AtLogOn -User $userId
$principal = New-ScheduledTaskPrincipal -UserId $userId -LogonType Interactive -RunLevel Limited
$settings = New-ScheduledTaskSettingsSet -RestartCount 3 -RestartInterval (New-TimeSpan -Minutes 1) `
    -ExecutionTimeLimit ([TimeSpan]::Zero) -MultipleInstances IgnoreNew `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
Register-ScheduledTask -TaskName $name -Action $action -Trigger $trigger -Principal $principal `
    -Settings $settings -Description 'LighthousePM v0.4 Alpha (Lighthouse 1.0)'
Write-Host "Registered $name. Starts at next logon; no immediate launch requested."
