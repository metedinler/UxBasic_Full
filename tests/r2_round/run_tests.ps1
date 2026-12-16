param([Alias('Uxb')][string]$Compiler = (Join-Path $PSScriptRoot '..\..\bin\uxb.exe'))
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$pass = 0; $fail = 0
function Check([string]$name, [scriptblock]$body) {
    try { & $body; if ($LASTEXITCODE -eq 0) { $script:pass++; Write-Host "PASS $name" } else { $script:fail++; Write-Host "FAIL $name (rc=$LASTEXITCODE)" } }
    catch { $script:fail++; Write-Host "FAIL ${name}: $($_.Exception.Message)" }
}
Check 'ROUND default ties-to-even' {
    $raw = @(& $Compiler run (Join-Path $root 'round.uxb') --interpreter-backend AST --out-root (Join-Path $root 'out\default') 2>&1 | ForEach-Object { $_.ToString().Trim() } | Where-Object { $_ -match '^-?[0-9]+$' })
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    $expected = @('2','4','-2','-4','2','-3')
    if (($raw -join '|') -ne ($expected -join '|')) { throw "ROUND default output mismatch: $($raw -join '|')" }
}
Check 'ROUND contextual modes' {
    $raw = @(& $Compiler run (Join-Path $root 'modes.uxb') --interpreter-backend AST --out-root (Join-Path $root 'out\modes') 2>&1 | ForEach-Object { $_.ToString().Trim() } | Where-Object { $_ -match '^-?[0-9]+$' })
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    $expected = @('2','3','-3','-3','-2','-2')
    if (($raw -join '|') -ne ($expected -join '|')) { throw "ROUND modes output mismatch: $($raw -join '|')" }
}
Check 'ROUND rejects text' {
    & $Compiler sem (Join-Path $root '..\r2_round_negative\negative_text.uxb') --out-root (Join-Path $root 'out\negative') 2>&1 | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'ROUND text argument was accepted' }
    $global:LASTEXITCODE = 0
}
Write-Host "TOTAL PASS=$pass FAIL=$fail"
Write-Host "Toplam: $($pass + $fail) PASS: $pass FAIL: $fail"
if ($fail -ne 0) { exit 1 }
