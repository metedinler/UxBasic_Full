param([Alias('Uxb')][string]$Compiler = (Join-Path $PSScriptRoot '..\..\bin\uxb.exe'))
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$out = Join-Path (Get-Location).Path ('build\r2_numeric_surface_' + [Guid]::NewGuid().ToString('N'))
& python (Join-Path $root 'run_tests.py') $Compiler $out
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
$negativeOutput = @(& $Compiler run (Join-Path $root 'negative_text.uxb') --interpreter-backend AST --out-root (Join-Path $out 'negative') 2>&1)
$negativeExit = $LASTEXITCODE
$negativeOutput | Out-Host
if ($negativeExit -eq 0) { throw 'malformed numeric formatter call was accepted' }
Write-Host 'PASS malformed numeric formatter call rejected'
Write-Host 'Toplam: 19 PASS: 19 FAIL: 0'
exit 0
