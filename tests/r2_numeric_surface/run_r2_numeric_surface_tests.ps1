param([Alias('Uxb')][string]$Compiler = (Join-Path $PSScriptRoot '..\..\bin\uxb.exe'))
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$out = Join-Path (Get-Location).Path ('build\r2_numeric_surface_' + [Guid]::NewGuid().ToString('N'))
& python (Join-Path $root 'run_tests.py') $Compiler $out
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
exit 0
