param([Alias('Uxb')][string]$Compiler = (Join-Path $PSScriptRoot '..\..\bin\uxb.exe'))
$ErrorActionPreference = 'Stop'
$out = Join-Path (Get-Location).Path ('build\r2_collection_wasm_' + [Guid]::NewGuid().ToString('N'))
& python (Join-Path $PSScriptRoot 'run_tests.py') $Compiler $out
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
$negative = @(& $Compiler sem (Join-Path $PSScriptRoot '..\r2_collection_js\negative_invalid.uxb') --out-root (Join-Path $out 'negative') 2>&1)
$negativeExit = $LASTEXITCODE
$negative | Out-Host
if ($negativeExit -eq 0) { throw 'invalid STATIC collection operand was accepted' }
Write-Host 'PASS invalid STATIC collection operand rejected'
Write-Host 'Toplam: 2 PASS: 2 FAIL: 0'
exit 0
