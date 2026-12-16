# ARVILO PowerShell session activation.
# Dot-source this file to define a session-local command without changing PATH,
# the PowerShell profile, registry, or any other project installation.
$arviloRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..\..\..'))
$global:ARVILOEntryPoint = Join-Path $arviloRoot 'arvilo.cmd'
if (-not (Test-Path -LiteralPath $global:ARVILOEntryPoint -PathType Leaf)) {
    throw "ARVILO entry point was not found at: $global:ARVILOEntryPoint"
}
function global:arvilo {
    & $global:ARVILOEntryPoint @args
}
Remove-Variable arviloRoot -ErrorAction SilentlyContinue
Write-Host 'ARVILO command enabled for this PowerShell session.' -ForegroundColor Green
