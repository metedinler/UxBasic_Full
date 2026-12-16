param([Alias('Uxb')][string]$Compiler = (Join-Path $PSScriptRoot '..\..\bin\uxb.exe'))
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$raw = @(& $Compiler run (Join-Path $root 'len_selectors.uxb') --interpreter-backend AST --out-root (Join-Path $root 'out\positive') 2>&1 | ForEach-Object { $_.ToString().Trim() } | Where-Object { $_ -match '^[0-9]+$' })
if ($LASTEXITCODE -ne 0 -or ($raw -join '|') -ne '9|5|4|4') { throw "LEN selector output mismatch: $($raw -join '|')" }
$negative = @(& $Compiler run (Join-Path $root 'neg_len_selector.uxb') --interpreter-backend AST --out-root (Join-Path $root 'out\negative') 2>&1)
$negativeExit = $LASTEXITCODE
if ($negativeExit -eq 0) { throw 'LEN ASCII accepted non-ASCII text' }
$negative | Out-Host
Write-Host 'PASS LEN selectors positive and ASCII negative'
Write-Host 'Toplam: 2 PASS: 2 FAIL: 0'
exit 0
