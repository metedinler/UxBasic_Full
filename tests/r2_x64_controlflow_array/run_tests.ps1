param(
    [string]$Uxb = '',
    [string]$Compiler = (Join-Path $PSScriptRoot '..\..\build\compiler\uxb_x64.new.exe')
)
if ($Uxb) { $Compiler = $Uxb }
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$passed = 0; $failed = 0
function Check([string]$name, [bool]$ok, [string]$detail='') {
    if ($ok) { Write-Host "PASS $name"; $script:passed++ }
    else { Write-Host "FAIL $name $detail"; $script:failed++ }
}
function RunX64([string]$file) {
    $out = Join-Path $env:TEMP ("uxb_s203_" + [IO.Path]::GetRandomFileName())
    New-Item -ItemType Directory -Force -Path $out | Out-Null
    $text = (& $Compiler run (Join-Path $PSScriptRoot $file) --target x64 --build-x64 --out-root $out 2>&1 | Out-String)
    [pscustomobject]@{ Code=$LASTEXITCODE; Text=$text }
}
$r = RunX64 'dim_after_assert_call.uxb'
Check 'ASSERT + CALL + DIM + indexed x64' ($r.Code -eq 0 -and $r.Text -match '(?m)^6\s*$') $r.Text
$r = RunX64 'dim_after_try_throw.uxb'
Check 'TRY/THROW + CALL + DIM + indexed x64' ($r.Code -eq 0 -and $r.Text -match '(?m)^caught\s*$' -and $r.Text -match '(?m)^6\s*$') $r.Text
$neg = (& $Compiler run (Join-Path $PSScriptRoot 'invalid_index_type.uxb') --target x64 2>&1 | Out-String)
Check 'malformed DIM rejected' ($LASTEXITCODE -ne 0 -or $neg -match '(?i)error|invalid|syntax|parse') $neg
Write-Host "Toplam: $($passed + $failed) PASS: $passed FAIL: $failed"
if ($failed -ne 0) { exit 1 }
