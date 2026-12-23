# Remove only the per-user v0.4 task; keep code, config and logs for review.
[CmdletBinding(SupportsShouldProcess)]
param()
$ErrorActionPreference = 'Stop'
if (Get-Process -Name vrserver -ErrorAction SilentlyContinue) {
    throw 'Close SteamVR and wait for physical standby first.'
}
$sid = [Security.Principal.WindowsIdentity]::GetCurrent().User.Value
$name = "Lighthouse Power Manager v04 $sid"
$task = Get-ScheduledTask -TaskName $name -ErrorAction SilentlyContinue
if ($task) {
    if (!$PSCmdlet.ShouldProcess($name, 'Disable, stop and unregister v0.4 task')) { return }
    Disable-ScheduledTask -TaskName $name | Out-Null
    Stop-ScheduledTask -TaskName $name
    Unregister-ScheduledTask -TaskName $name -Confirm:$false
}
Write-Host 'v0.4 task removed (or did not exist). Files, config and logs retained.'
Write-Host 'Ensure foreground instances are stopped; inspect physical standby before leaving.'
Write-Host 'After backing up wanted data, manually remove the v0.4 folder if desired.'
