# tests/r2_contracts: R2 D30-25 / N07 (yol haritasi A12) REQUIRES / ENSURES / OLD / RESULT.
# Her program alti yolda kosulur: AST, MIR yorumlayici; eski AST-x64 ve MIR-x64 native (bld --run); JS (js + node);
# WASM (wat --emit-wasm + tools\wabt\bin\wat2wasm.exe + node run_wasm.js). wat2wasm yoksa WASM durumlari "atlandi" sayilir.
# Olumlu durumlar ciktiyi satir satir denetler; olumsuz durumlar sifirdan farkli cikis + adli tani ister.
# Kullanim: pwsh tests\r2_contracts\run_tests.ps1 [-Uxb bin\uxb_<ad>.exe] [-RuntimeDir <klasor>] [-SkipNative] [-SkipJs] [-SkipWasm]
param(
    [string]$Uxb = '',
    [string]$RuntimeDir = '',
    [switch]$SkipNative,
    [switch]$SkipJs,
    [switch]$SkipWasm
)
$ErrorActionPreference = 'Continue'
$here = $PSScriptRoot
$root = Split-Path -Parent (Split-Path -Parent $here)
if ($Uxb -eq '') { $Uxb = Join-Path $root 'bin\uxb.exe' }
$Uxb = (Resolve-Path -LiteralPath $Uxb).Path
$work = Join-Path $env:TEMP ('uxb_r2_contracts_' + [guid]::NewGuid().ToString('N').Substring(0, 8))
New-Item -ItemType Directory -Force -Path $work | Out-Null
$wat2wasm = Join-Path $root 'tools\wabt\bin\wat2wasm.exe'
if (-not $SkipWasm -and -not (Test-Path -LiteralPath $wat2wasm)) {
    Write-Host "UYARI: $wat2wasm yok; WASM durumlari atlanacak"
    $SkipWasm = [switch]::new($true)
}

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
        'WASM'   {
            $wd = Join-Path $work $base
            New-Item -ItemType Directory -Force -Path $wd | Out-Null
            $out = & $Uxb wat $src --emit-wasm --wat-out (Join-Path $wd 'program.wat') --wasm-out (Join-Path $wd 'program.wasm') --wat2wasm $wat2wasm --out-root $wd 2>&1
            if ($LASTEXITCODE -ne 0) { return @{ rc = $LASTEXITCODE; lines = (Get-CleanLines $out) } }
            $runner = Join-Path $wd 'run_wasm.js'
            if (-not (Test-Path -LiteralPath $runner)) { return @{ rc = 99; lines = @('run_wasm.js uretilmedi') } }
            $run = & node $runner 2>&1
            return @{ rc = $LASTEXITCODE; lines = (Get-CleanLines $run) }
        }
    }
}

function Test-RouteSkipped([string]$r) {
    if ($SkipNative -and $r -like 'X64*') { return $true }
    if ($SkipJs -and $r -eq 'JS') { return $true }
    if ($SkipWasm -and $r -eq 'WASM') { return $true }
    return $false
}

function Test-Positive([string]$file, [string[]]$routes, [string[]]$expect) {
    foreach ($r in $routes) {
        if (Test-RouteSkipped $r) { $script:skip++; continue }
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
        if (Test-RouteSkipped $r) { $script:skip++; continue }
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

$all = @('AST', 'MIR', 'X64AST', 'X64MIR', 'JS', 'WASM')
Test-Positive 'pos_temel.uxb' $all @('8', '2.5')
Test-Positive 'pos_cikislar.uxb' $all @('10', '20', '30', '120')
Test-Positive 'pos_yakala.uxb' $all @('THROW UXB_CONTRACT_REQUIRES: kok: x >= 0', 'THROW govde hatasi', '3', '99')   # __ERR_MESSAGE bicimi: 'THROW <deger>' (kullanici THROW'u ile ayni)
Test-Positive 'pos_baglamsal.uxb' $all @('4', '5')
Test-Positive 'pos_metin_genel.uxb' $all @('Selam Ayse', '2')
Test-Positive 'pos_uc_durumlar.uxb' $all @('16', '10', '3', '4.75')
# Calisma zamani ihlalleri: adli tani, sifirdan farkli cikis.
Test-Negative 'neg_requires.uxb' $all 'UXB_CONTRACT_REQUIRES: bol: b <> 0'
Test-Negative 'neg_ensures.uxb' $all 'UXB_CONTRACT_ENSURES: yanlis: RESULT > x'
Test-Negative 'neg_old_sub.uxb' $all 'UXB_CONTRACT_ENSURES: arttir: x = OLD(x) + n'
# Derleme hatalari: her yolda ayni tani.
Test-Negative 'neg_old_requires.uxb' $all 'UXB_CONTRACT_OLD_SCOPE'
Test-Negative 'neg_result_sub.uxb' $all 'UXB_CONTRACT_RESULT_SCOPE'
Test-Negative 'neg_old_ifade.uxb' $all 'UXB_CONTRACT_OLD_OPERAND'
Test-Negative 'neg_old_dizi.uxb' $all 'UXB_CONTRACT_OLD_SCALAR_ONLY'
Test-Negative 'neg_konum.uxb' $all 'UXB_CONTRACT_CLAUSE_POSITION'
Test-Negative 'neg_invariant.uxb' $all 'UXB_CONTRACT_INVARIANT_PLACEMENT'
Test-Negative 'neg_ust_duzey.uxb' $all 'UXB_CONTRACT_CLAUSE_POSITION'
Test-Negative 'neg_metot.uxb' $all 'UXB_CONTRACT_CLAUSE_POSITION'
Remove-Item -LiteralPath $work -Recurse -Force -ErrorAction SilentlyContinue
Write-Host ''
Write-Host "SONUC: $pass gecti, $fail kaldi, $skip atlandi"
if ($fail -gt 0) {
    Write-Host ('Dusenler: ' + ($failed -join ', '))
    exit 1
}
exit 0
