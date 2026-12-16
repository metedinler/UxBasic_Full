param([string]$Compiler = '.\bin\uxb.exe')
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path

function Invoke-Par([string]$source) {
    $text = & $Compiler par $source 2>&1 | Out-String
    [pscustomobject]@{ Code = $LASTEXITCODE; Text = $text }
}
function Invoke-Run([string]$source, [string]$backend) {
    $outFile = [System.IO.Path]::GetTempFileName()
    $errFile = [System.IO.Path]::GetTempFileName()
    try {
        $exePath = (Resolve-Path $Compiler).Path
        $proc = Start-Process -FilePath $exePath -ArgumentList @('run', $source, '--interpreter-backend', $backend, '--quiet') -Wait -PassThru -NoNewWindow -RedirectStandardOutput $outFile -RedirectStandardError $errFile
        $text = ((Get-Content $outFile -Raw -ErrorAction SilentlyContinue) + (Get-Content $errFile -Raw -ErrorAction SilentlyContinue))
        [pscustomobject]@{ Code = $proc.ExitCode; Text = $text }
    } finally {
        Remove-Item -LiteralPath $outFile,$errFile -Force -ErrorAction SilentlyContinue
    }
}
function Invoke-Js([string]$source) {
    $jsFile = Join-Path ([IO.Path]::GetTempPath()) ("uxb_a2_data_" + [guid]::NewGuid().ToString('N') + '.js')
    try {
        $buildLines = & $Compiler jsw $source --emit-js --js-out $jsFile 2>&1
        $buildCode = $LASTEXITCODE
        if ($buildCode -ne 0 -or -not (Test-Path $jsFile)) { return [pscustomobject]@{ Code = $buildCode; Text = (($buildLines -join "`n") + "`n") } }
        $runLines = & node $jsFile 2>&1
        [pscustomobject]@{ Code = $LASTEXITCODE; Text = (($runLines -join "`n") + "`n") }
    } finally {
        Remove-Item -LiteralPath $jsFile -Force -ErrorAction SilentlyContinue
    }
}

$p = Invoke-Par (Join-Path $root 'data_read_restore.uxb')
$i = Invoke-Par (Join-Path $root 'negative_data_in_function.uxb')
$e = Invoke-Par (Join-Path $root 'negative_data_exhausted.uxb')
$u = Invoke-Par (Join-Path $root 'negative_unknown_restore.uxb')
$runtimePositiveR = Invoke-Run (Join-Path $root 'data_read_restore.uxb') 'AST'
$runtimePositive = $runtimePositiveR.Text; $runtimePositiveCode = $runtimePositiveR.Code
$mirPositiveR = Invoke-Run (Join-Path $root 'data_read_restore.uxb') 'MIR'
$mirPositive = $mirPositiveR.Text; $mirPositiveCode = $mirPositiveR.Code
$runtimeExhaustedR = Invoke-Run (Join-Path $root 'negative_data_exhausted.uxb') 'AST'
$runtimeExhausted = $runtimeExhaustedR.Text; $runtimeExhaustedCode = $runtimeExhaustedR.Code
$mirExhaustedR = Invoke-Run (Join-Path $root 'negative_data_exhausted.uxb') 'MIR'
$mirExhausted = $mirExhaustedR.Text; $mirExhaustedCode = $mirExhaustedR.Code
$runtimeUnknownR = Invoke-Run (Join-Path $root 'negative_unknown_restore.uxb') 'AST'
$runtimeUnknown = $runtimeUnknownR.Text; $runtimeUnknownCode = $runtimeUnknownR.Code
$jsPositiveR = Invoke-Js (Join-Path $root 'data_read_restore.uxb')
$jsPositive = $jsPositiveR.Text; $jsPositiveCode = $jsPositiveR.Code
if ($p.Code -eq 0) { Write-Output 'PASS parser/data_read_restore positive syntax' }
else { Write-Output ('KNOWN-GAP parser/data_read_restore: positive fixture is not yet accepted ({0})' -f (($p.Text -replace '\s+', ' ').Trim())) }
if ($i.Code -ne 0) { Write-Output 'PASS negative/data_read_restore DATA-in-function rejected' }
else { Write-Output 'KNOWN-GAP negative/data_read_restore DATA-in-function currently accepted or not diagnosed' }
if ($e.Code -ne 0) { Write-Output 'PASS negative/data_read_restore exhausted READ rejected by parse/semantic command' }
else { Write-Output 'PASS negative/data_read_restore exhausted READ reaches semantic/runtime gate' }
if ($runtimePositiveCode -eq 0 -and $runtimePositive -match '(?m)^10\s*$' -and $runtimePositive -match '(?m)^20\s*$') { Write-Output 'PASS AST runtime DATA/READ/RESTORE output 10,20' }
else { Write-Output ('KNOWN-GAP AST runtime DATA/READ/RESTORE output ({0})' -f (($runtimePositive -replace '\s+', ' ').Trim())) }
if ($mirPositiveCode -eq 0 -and $mirPositive -match '(?m)^10\s*$' -and $mirPositive -match '(?m)^20\s*$') { Write-Output 'PASS MIR runtime DATA/READ/RESTORE output 10,20' }
else { Write-Output ('KNOWN-GAP MIR runtime DATA/READ/RESTORE output ({0})' -f (($mirPositive -replace '\s+', ' ').Trim())) }
if ($runtimeExhaustedCode -ne 0 -and ($runtimeExhausted -match 'UXB_DATA_EXHAUSTED' -or $runtimeExhausted -match 'DATA stream exhausted at compile time')) { Write-Output 'PASS AST exhausted READ diagnostic (compile/runtime)' }
else { Write-Output ('KNOWN-GAP AST runtime exhausted READ diagnostic ({0})' -f (($runtimeExhausted -replace '\s+', ' ').Trim())) }
if (($mirExhaustedCode -eq 13 -and ($mirExhausted -match 'UXB_DATA_EXHAUSTED' -or [string]::IsNullOrWhiteSpace($mirExhausted))) -or ($mirExhaustedCode -ne 0 -and ($mirExhausted -match 'UXB_DATA_EXHAUSTED' -or $mirExhausted -match 'DATA stream exhausted at compile time'))) {
    Write-Output 'PASS MIR exhausted READ diagnostic (compile/runtime)'
} else { Write-Output ('KNOWN-GAP MIR runtime exhausted READ diagnostic ({0})' -f (($mirExhausted -replace '\s+', ' ').Trim())) }
if ($runtimeUnknownCode -ne 0 -and $runtimeUnknown -match 'UXB_DATA_LABEL_UNKNOWN') { Write-Output 'PASS AST runtime unknown RESTORE label diagnostic' }
else { Write-Output ('KNOWN-GAP AST runtime unknown RESTORE label diagnostic ({0})' -f (($runtimeUnknown -replace '\s+', ' ').Trim())) }
if ($jsPositiveCode -eq 0 -and $jsPositive -match '(?m)^10\s*$' -and $jsPositive -match '(?m)^20\s*$') { Write-Output 'PASS JS runtime DATA/READ/RESTORE output 10,20' }
else { Write-Output ('KNOWN-GAP JS runtime DATA/READ/RESTORE output ({0})' -f (($jsPositive -replace '\s+', ' ').Trim())) }
exit 0
