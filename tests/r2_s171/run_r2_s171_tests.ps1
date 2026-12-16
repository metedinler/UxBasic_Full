param([Alias('Uxb')][string]$Compiler = (Join-Path $PSScriptRoot '..\..\bin\uxb.exe'))
$ErrorActionPreference = 'Stop'
& python (Join-Path $PSScriptRoot 'run_tests.py') $Compiler
exit $LASTEXITCODE
