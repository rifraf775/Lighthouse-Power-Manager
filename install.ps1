# Install side-by-side without altering the original v0.3 task or files.
[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
$root = Join-Path $env:LOCALAPPDATA 'LighthousePM-v04'
if (Test-Path -LiteralPath $root) {
    throw "Destination already exists: $root. No existing files will be overwritten."
}
$null = Get-Command py -ErrorAction Stop
& py -3.13 -c "import sys; print(sys.version)"
if ($LASTEXITCODE -ne 0) { throw 'Install Python 3.13 first.' }
$null = New-Item -ItemType Directory -Path $root
$files = @('manager.py','launcher.py','configuration.py','configure.py','instance_lock.py',
    'config.example.json','requirements.txt','requirements-windows-reference.txt',
    'enable-autostart.ps1','uninstall.ps1','README.md','START_HERE_PL.md','CHANGELOG.md',
    'THIRD_PARTY_NOTICES.md','.gitignore')
foreach ($file in $files) {
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot $file) -Destination $root
}
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'docs') -Destination $root -Recurse
& py -3.13 -m venv (Join-Path $root '.venv')
if ($LASTEXITCODE -ne 0) { throw 'venv creation failed; inspect the new folder before retrying.' }
$python = Join-Path $root '.venv\Scripts\python.exe'
& $python -m pip install -r (Join-Path $root 'requirements-windows-reference.txt')
if ($LASTEXITCODE -ne 0) { throw 'Dependency installation failed; no task was created.' }
& $python -m pip check
if ($LASTEXITCODE -ne 0) { throw 'Dependency consistency check failed.' }
Write-Host "Installed in $root. No Bluetooth commands sent and no task registered."
Write-Host "Next: follow START_HERE_PL.md / docs\INSTALL.md. Close VR before switching managers."
