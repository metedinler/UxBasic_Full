# tests/validation: validate-all kapisinin "gerekli dogrulama testleri" (validation_required_tests_check.py)
# icin istedigi dort program + bir olumsuz durum, bes yolda gercekten kosulur ve degeri denetlenir.
# Yollar: AST, MIR yorumlayici; eski AST-x64 ve MIR-x64 native (bld --run); JS (js + node).
# Kullanim: pwsh tests\validation\run_validation_tests.ps1 [-Uxb bin\uxb_<ad>.exe] [-RuntimeDir <klasor>] [-SkipNative] [-SkipJs]
param(
    [string]$Uxb = '',
    [string]$RuntimeDir = '',
    [switch]$SkipNative,
    [switch]$SkipJs
)
$ErrorActionPreference = 'Continue'
$here = $PSScriptRoot
$root = Split-Path -Parent (Split-Path -Parent $here)
if ($Uxb -eq '') { $Uxb = Join-Path $root 'bin\uxb.exe' }
$Uxb = (Resolve-Path -LiteralPath $Uxb).Path
$work = Join-Path $env:TEMP ('uxb_validation_' + [guid]::NewGuid().ToString('N').Substring(0, 8))
New-Item -ItemType Directory -Force -Path $work | Out-Null

$pass = 0; $fail = 0; $skip = 0
$failed = @()

function Get-CleanLines($lines) {
    return @($lines | ForEach-Object { "$_" } | Where-Object { $_ -notmatch '^INFO' -and $_.Trim() -ne '' } | ForEach-Object { $_.TrimEnd() })
}

function Invoke-Route([string]$file, [string]$route) {
    $src = Join-Path $here $file
    $base = [IO.Path]::GetFileNameWithoutExtension($file) + '_' + $route
    $rtArgs = @()
    if ($RuntimeDir -ne '') { $rtArgs = @('--runtime-dir', $RuntimeDir) }
    switch ($route) {
        'AST'    { $out = & $Uxb run $src -e AST 2>&1; return @{ rc = $LASTEXITCODE; lines = (Get-CleanLines $out) } }
        'MIR'    { $out = & $Uxb run $src -e MIR 2>&1; return @{ rc = $LASTEXITCODE; lines = (Get-CleanLines $out) } }
        'X64AST' { $exe = Join-Path $work "$base.exe"; $out = & $Uxb bld $src -x AST -o $exe @rtArgs --run 2>&1; return @{ rc = $LASTEXITCODE; lines = (Get-CleanLines $out) } }
        'X64MIR' { $exe = Join-Path $work "$base.exe"; $out = & $Uxb bld $src -x MIR -o $exe @rtArgs --run 2>&1; return @{ rc = $LASTEXITCODE; lines = (Get-CleanLines $out) } }
        'JS'     {
            $js = Join-Path $work "$base.js"
            $out = & $Uxb js $src -o $js 2>&1
            if ($LASTEXITCODE -ne 0) { return @{ rc = $LASTEXITCODE; lines = (Get-CleanLines $out) } }
            $run = & node $js 2>&1
            return @{ rc = $LASTEXITCODE; lines = (Get-CleanLines $run) }
        }
    }
}

function Test-Positive([string]$file, [string[]]$routes, [string[]]$expect) {
    foreach ($r in $routes) {
        if ($SkipNative -and $r -like 'X64*') { $script:skip++; continue }
        if ($SkipJs -and $r -eq 'JS') { $script:skip++; continue }
        $res = Invoke-Route $file $r
        $got = ($res.lines -join ' | ')
        $want = ($expect -join ' | ')
        if ($res.rc -eq 0 -and $got -eq $want) {
            $script:pass++; Write-Host "PASS $file [$r]"
        } else {
            $script:fail++; $script:failed += "$file [$r]"
            Write-Host "FAIL $file [$r] rc=$($res.rc)"
            Write-Host "     beklenen: $want"
            Write-Host "     gelen   : $got"
        }
    }
}

function Test-Negative([string]$file, [string[]]$routes, [string]$mustContain) {
    foreach ($r in $routes) {
        if ($SkipNative -and $r -like 'X64*') { $script:skip++; continue }
        if ($SkipJs -and $r -eq 'JS') { $script:skip++; continue }
        $res = Invoke-Route $file $r
        $got = ($res.lines -join ' | ')
        if ($res.rc -ne 0 -and $got -like "*$mustContain*") {
            $script:pass++; Write-Host "PASS $file [$r] (beklenen ret)"
        } else {
            $script:fail++; $script:failed += "$file [$r]"
            Write-Host "FAIL $file [$r] rc=$($res.rc) - ret bekleniyordu ('$mustContain')"
            Write-Host "     gelen   : $got"
        }
    }
}

$all = @('AST', 'MIR', 'X64AST', 'X64MIR', 'JS')
Test-Positive 'enum_to_x64_ast.bas' $all @('1', '42')
Test-Positive 'enum_to_mir_x64.bas' $all @('acik', '1')
Test-Positive 'enum_to_js.bas' $all @('20', 'esit')
# BIGINT: AST/MIR dogru; eski AST-x64 sessizce yanlis deger, MIR-x64 baglama hatasi, JS acik ret -> S-760 (acik).
Test-Positive 'numeric_literals_bigint.bas' $all @('255', '63', '10', '12345678901234567890', '24691357802469135780')
Test-Negative 'enum_implicit_assign_reject.bas' @('AST', 'MIR', 'X64MIR', 'JS') 'explicit cast'

Remove-Item -LiteralPath $work -Recurse -Force -ErrorAction SilentlyContinue
Write-Host ''
Write-Host "SONUC: $pass gecti, $fail kaldi, $skip atlandi"
if ($fail -gt 0) {
    Write-Host ('Dusenler: ' + ($failed -join ', '))
    exit 1
}
exit 0
