param([Alias('Uxb')][string]$Compiler = (Join-Path $PSScriptRoot '..\..\bin\uxb.exe'))
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$pass = 0; $fail = 0
function Check([string]$name, [scriptblock]$body) {
    try { & $body; if ($LASTEXITCODE -eq 0) { $script:pass++; Write-Host "PASS $name" } else { $script:fail++; Write-Host "FAIL $name (rc=$LASTEXITCODE)" } }
    catch { $script:fail++; Write-Host "FAIL ${name}: $($_.Exception.Message)" }
}
Check 'VALF64 accepts H/O/B and 0x/0o/0b radix forms' {
    $raw = @(& $Compiler run (Join-Path $root 'radix.uxb') --interpreter-backend AST --out-root (Join-Path $root 'out_radix') 2>&1 | ForEach-Object { $_.ToString().Trim() } | Where-Object { $_ -match '^-?[0-9]+$' })
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    $expected = @('31','255','15','5','31','15','5')
    if (($raw -join '|') -ne ($expected -join '|')) { throw "VALF64 radix output mismatch: $($raw -join '|')" }
}
Check 'VALF64 rejects unsupported radix prefix at runtime' {
    & $Compiler run (Join-Path $root 'negative_invalid.uxb') --interpreter-backend AST --out-root (Join-Path $root 'out_invalid') 2>&1 | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'unsupported radix prefix was accepted' }
    $global:LASTEXITCODE = 0
}
Write-Host "TOTAL PASS=$pass FAIL=$fail"
Write-Host "Toplam: $($pass + $fail) PASS: $pass FAIL: $fail"
if ($fail -ne 0) { exit 1 }
