param([Alias('Uxb')][string]$Compiler = (Join-Path $PSScriptRoot '..\..\bin\uxb.exe'))
$ErrorActionPreference = 'Stop'
$out = Join-Path (Get-Location).Path ('build\r2_wstring_each_' + [Guid]::NewGuid().ToString('N'))
& python (Join-Path $PSScriptRoot 'run_tests.py') $Compiler $out
exit $LASTEXITCODE
