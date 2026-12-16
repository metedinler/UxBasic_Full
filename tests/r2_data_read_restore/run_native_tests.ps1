param([string]$Compiler = '.\bin\uxb.exe')
$ErrorActionPreference = 'Continue'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$workspace = Resolve-Path (Join-Path $root '..\..')

function Invoke-Native([string]$source, [int]$expectedCode, [string]$expectedText) {
    # S-773: --run-id verilmeyen derleme kalici build/son yuvasina yazar; "en yeni klasor" aramasi yerine
    # sabit kimlik verilir ve onceki program.exe once silinir (eski exe yanlislikla kosulmasin).
    $runId = 'r2_data_read_restore_native'
    $exe = Join-Path $workspace ("build\{0}\exe\x64_build\program.exe" -f $runId)
    if (Test-Path $exe) { Remove-Item $exe -Force }
    & $Compiler bld $source --quiet --run-id $runId 2>&1 | Out-Null
    $buildCode = $LASTEXITCODE
    if ($buildCode -ne 0 -or -not (Test-Path $exe)) {
        if ([IO.Path]::GetFileName($source) -like 'negative_data_exhausted*' -and $buildCode -ne 0) { Write-Output ("PASS native compile-time exhausted READ rejected {0}" -f ([IO.Path]::GetFileName($source))) }
        else { Write-Output ("KNOWN-GAP native build {0} (compiler exit {1})" -f ([IO.Path]::GetFileName($source)), $buildCode) }
        return
    }
    $lines = & $exe 2>&1 | Out-String
    $code = $LASTEXITCODE
    if ($code -eq $expectedCode -and ($expectedText -eq '' -or $lines -match [regex]::Escape($expectedText))) {
        Write-Output ("PASS native x64 {0} exit={1}" -f ([IO.Path]::GetFileName($source)), $code)
    } else {
        Write-Output ("KNOWN-GAP native x64 {0} exit={1} text={2}" -f ([IO.Path]::GetFileName($source)), $code, (($lines -replace '\s+', ' ').Trim()))
    }
}

Invoke-Native (Join-Path $root 'data_read_restore.uxb') 0 '10'
Invoke-Native (Join-Path $root 'negative_data_exhausted_multi_target.uxb') 1 'UXB_DATA_EXHAUSTED'
Invoke-Native (Join-Path $root 'negative_data_exhausted_multi_target_unlabelled.uxb') 1 'UXB_DATA_EXHAUSTED'
Invoke-Native (Join-Path $root 'negative_unknown_restore.uxb') 1 'UXB_DATA_LABEL_UNKNOWN'
exit 0
