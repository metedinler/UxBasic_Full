# R2 D30-11. LEN rejects non-ASCII data at execution time.
param([string]$Compiler = (Join-Path $PSScriptRoot '../../bin/uxb.exe'))
$ErrorActionPreference = 'Stop'
$Compiler = (Resolve-Path -LiteralPath $Compiler).Path
$positive = Join-Path $PSScriptRoot 'len_selectors.uxb'
$negative = Join-Path $PSScriptRoot 'neg_len_selector.uxb'
foreach ($backend in 'AST','MIR') {
    $lines = @(& $Compiler run $positive --interpreter-backend $backend 2>&1)
    $rc = $LASTEXITCODE
    $program = @($lines | Where-Object { $_ -notmatch '^INFO:' -and "$_".Trim() })
    if ($rc -ne 0 -or ($program -join ',') -ne '9,5,4,4') {
        throw "$backend LEN failed (rc=$rc) $lines"
    }
    Write-Output "PASS $backend UTF8 UTF16 UTF32 CODEPOINT"
    $lines = @(& $Compiler run $negative --interpreter-backend $backend 2>&1)
    if ($LASTEXITCODE -eq 0 -or ($lines -join ' ') -notmatch 'LEN invalid selector or text encoding: ASCII') {
        throw "$backend ASCII rejection failed $lines"
    }
    Write-Output "PASS $backend ASCII rejection"
}
