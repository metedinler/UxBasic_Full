param([Alias('Uxb')][string]$Compiler = (Join-Path $PSScriptRoot '..\..\bin\uxb.exe'))
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$pass = 0; $fail = 0
function Check([string]$name, [scriptblock]$body) {
    try { & $body; if ($LASTEXITCODE -eq 0) { $script:pass++; Write-Host "PASS $name" } else { $script:fail++; Write-Host "FAIL $name (rc=$LASTEXITCODE)" } }
    catch { $script:fail++; Write-Host ("FAIL " + $name + ": " + $_.Exception.Message) }
}
Check 'hex literals assigned to F64 preserve integer value' {
    $raw = @(& $Compiler run (Join-Path $root 'hex_float.uxb') --interpreter-backend AST --out-root (Join-Path $root 'out\positive') 2>&1 | ForEach-Object { $_.ToString().Trim() } | Where-Object { $_ -match '^[0-9]+$' })
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    $expected = @('255','140703434036856')
    if (($raw -join '|') -ne ($expected -join '|')) { throw "hex F64 output mismatch: $($raw -join '|')" }
}
Check 'malformed hex literal is rejected by lexer' {
    & $Compiler sem (Join-Path $root 'negative_malformed.uxb') --out-root (Join-Path $root 'out\negative') 2>&1 | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'malformed hex literal was accepted' }
    $global:LASTEXITCODE = 0
}
Write-Host "TOTAL PASS=$pass FAIL=$fail"
Write-Host "Toplam: $($pass + $fail) PASS: $pass FAIL: $fail"
if ($fail -ne 0) { exit 1 }
