# Sinkronisasi semua skill di repo ini ke folder skill aktif OpenCode.
# Pakai:  .\scripts\sync.ps1
# Jika PowerShell menolak script:
#   powershell -ExecutionPolicy Bypass -File .\scripts\sync.ps1
#
# Multi-platform (butuh Python, memakai scripts/install.py):
#   .\scripts\sync.ps1 -Targets all
#   .\scripts\sync.ps1 -Targets claude,codex,antigravity -Scope project
# Tanpa -Targets perilaku lama tetap: salin ke OpenCode saja.

param(
    [string]$SourceRoot = $null,
    [string]$TargetRoot = $null,
    [string]$Targets = $null,
    [ValidateSet("global", "project")][string]$Scope = "global"
)

if ($Targets) {
    $installer = Join-Path $PSScriptRoot "install.py"
    $py = Get-Command python -ErrorAction SilentlyContinue
    if (-not $py) { $py = Get-Command py -ErrorAction SilentlyContinue }
    if (-not $py) { throw "Python tidak ditemukan; install.py butuh Python (stdlib saja)." }
    & $py.Source $installer --target $Targets --scope $Scope
    exit $LASTEXITCODE
}

if (-not $SourceRoot) {
    $SourceRoot = Join-Path (Split-Path $PSScriptRoot -Parent) "skills"
}
if (-not $TargetRoot) {
    $TargetRoot = Join-Path $env:USERPROFILE ".config\opencode\skills"
}

if (-not (Test-Path $SourceRoot)) {
    throw "Folder skills tidak ditemukan: $SourceRoot"
}

New-Item -ItemType Directory -Force $TargetRoot | Out-Null

Get-ChildItem $SourceRoot -Directory | ForEach-Object {
    $target = Join-Path $TargetRoot $_.Name
    New-Item -ItemType Directory -Force $target | Out-Null
    Get-ChildItem $_.FullName | Copy-Item -Destination $target -Recurse -Force
    Write-Host "Synced $($_.Name) -> $target"
}

# Sinkronisasi juga .opencode/commands ke target OpenCode commands
$CommandsSource = Join-Path (Split-Path $PSScriptRoot -Parent) ".opencode\commands"
$CommandsTarget = Join-Path $env:USERPROFILE ".config\opencode\commands"
if (Test-Path $CommandsSource) {
    New-Item -ItemType Directory -Force $CommandsTarget | Out-Null
    Get-ChildItem $CommandsSource -File | Copy-Item -Destination $CommandsTarget -Recurse -Force
    Write-Host "Synced commands -> $CommandsTarget"
}

# Sinkronisasi juga .opencode/agents (subagent noa-flow) ke target OpenCode agents
$AgentsSource = Join-Path (Split-Path $PSScriptRoot -Parent) ".opencode\agents"
$AgentsTarget = Join-Path $env:USERPROFILE ".config\opencode\agents"
if (Test-Path $AgentsSource) {
    New-Item -ItemType Directory -Force $AgentsTarget | Out-Null
    Get-ChildItem $AgentsSource -File | Copy-Item -Destination $AgentsTarget -Recurse -Force
    Write-Host "Synced agents -> $AgentsTarget"
}
