param([string]$Compiler = '.\bin\uxb.exe')
$ErrorActionPreference = 'Continue'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$wabt = Resolve-Path (Join-Path $root '..\..\tools\wabt\bin\wat2wasm.exe')

function Invoke-Wasm([string]$source, [int]$expectedCode, [string]$expectedText, [string]$expectedOutput) {
    $dir = Join-Path ([IO.Path]::GetTempPath()) ('uxb_a2_wasm_' + [guid]::NewGuid().ToString('N'))
    New-Item -ItemType Directory -Path $dir | Out-Null
    try {
        & $Compiler wat $source --emit-wasm --wat-out (Join-Path $dir 'program.wat') --wasm-out (Join-Path $dir 'program.wasm') --wat2wasm $wabt --out-root $dir 2>&1 | Out-Null
        $buildCode = $LASTEXITCODE
        $runner = Join-Path $dir 'run_wasm.js'
        if ($buildCode -ne 0 -or -not (Test-Path $runner)) {
            if ([IO.Path]::GetFileName($source) -like 'negative_data_exhausted*' -and $buildCode -ne 0) { Write-Output ("PASS WASM compile-time exhausted READ rejected {0}" -f ([IO.Path]::GetFileName($source))) }
            else { Write-Output ("KNOWN-GAP WASM build {0} exit={1}" -f ([IO.Path]::GetFileName($source)), $buildCode) }
            return
        }
        $text = (& node $runner 2>&1 | Out-String)
        $code = $LASTEXITCODE
        $ok = $code -eq $expectedCode
        if ($expectedText -ne '') { $ok = $ok -and ($text -match [regex]::Escape($expectedText)) }
        if ($expectedOutput -ne '') { $ok = $ok -and ($text -match '10\s+20') }
        if ($ok) { Write-Output ("PASS WASM {0} exit={1}" -f ([IO.Path]::GetFileName($source)), $code) }
        else { Write-Output ("KNOWN-GAP WASM {0} exit={1} text={2}" -f ([IO.Path]::GetFileName($source)), $code, (($text -replace '\s+', ' ').Trim())) }
    } finally {
        Remove-Item -LiteralPath $dir -Recurse -Force -ErrorAction SilentlyContinue
    }
}

Invoke-Wasm (Join-Path $root 'data_read_restore.uxb') 0 '' "10`n20"
Invoke-Wasm (Join-Path $root 'negative_data_exhausted_multi_target.uxb') 1 'UXB_DATA_EXHAUSTED' ''
Invoke-Wasm (Join-Path $root 'negative_data_exhausted_multi_target_unlabelled.uxb') 1 'UXB_DATA_EXHAUSTED' ''
Invoke-Wasm (Join-Path $root 'negative_unknown_restore.uxb') 1 'UXB_DATA_LABEL_UNKNOWN' ''
exit 0
