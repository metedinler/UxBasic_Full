<#
.SYNOPSIS
uxlogic koprusu (Lua 5.4, SWI-Prolog, bulanik mantik) testleri: logic_smoke (olumlu), logic_negative (bozuk Lua, olmayan dosya, olmayan Prolog betigi) ve logic_prolog_with (PrologQueryWith: PATH'teki swipl olumlu; olmayan swipl, tirnakli hedef, olmayan betik olumsuz) programlari AST, MIR ve native x64 yollarinda kosulur, ciktilar expected/*.txt ile karsilastirilir.
Gerekenler: dist\libraries\bin\uxlogic.dll (runtime_ext\uxlogic\build_uxlogic.bat), lua54.dll, swipl (config\uxb_araclar.json). FFI izin listesi uyarilari (WARN: FFI ...) karsilastirmadan cikarilir; derleyici -q ile kosar.
#>
param(
    [string]$Uxb = (Join-Path $PSScriptRoot '..\..\bin\uxb.exe'),
    [string]$Motorlar = 'ast,mir,x64'
)
$ErrorActionPreference = 'Continue'
$Uxb = (Resolve-Path $Uxb).Path
$root = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$motorList = @($Motorlar -split ',' | ForEach-Object { $_.Trim().ToLowerInvariant() } | Where-Object { $_ })
$work = Join-Path ([IO.Path]::GetTempPath()) ("uxb_logic_" + [Guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $work | Out-Null
$pass = 0; $fail = 0
# S-775: logic_prolog_with "swipl" adini CreateProcess ile PATH'te arar; swipl klasoru PATH'in basina eklenir
# (UXB_SWIPL -> config\uxb_araclar.json 'swipl' -> ProgramFiles\swipl\bin).
$swiplExe = $env:UXB_SWIPL
if (-not $swiplExe) {
    $cfg = Join-Path $PSScriptRoot '..\..\config\uxb_araclar.json'
    if (Test-Path $cfg) { $swiplExe = (Get-Content -Raw $cfg | ConvertFrom-Json).swipl }
}
if (-not $swiplExe) { $swiplExe = Join-Path $env:ProgramFiles 'swipl\bin\swipl.exe' }
if ($swiplExe -and (Test-Path $swiplExe)) { $env:PATH = (Split-Path $swiplExe) + ';' + $env:PATH }
Push-Location $root
try {
    foreach ($name in 'logic_smoke', 'logic_negative', 'logic_prolog_with') {
        $src = Join-Path $PSScriptRoot "$name.uxb"
        $expected = ([IO.File]::ReadAllText((Join-Path $PSScriptRoot "expected\$name.txt")) -replace "`r", '').TrimEnd()
        foreach ($m in $motorList) {
            if ($m -eq 'x64') {
                # Her kosu yeni bos klasorde: bld'nin EXE yanina koydugu DLL kopyasi eski kalmasin.
                $exe = Join-Path $work ("{0}_{1}\{0}.exe" -f $name, [Guid]::NewGuid().ToString('N').Substring(0, 8))
                New-Item -ItemType Directory -Path (Split-Path $exe) | Out-Null
                $raw = & $Uxb bld $src -I . -o $exe --run --run-id "logic_bridges_$name" -q 2>&1
            } else {
                $raw = & $Uxb run $src -e $m -I . --run-id "logic_bridges_$name" -q 2>&1
            }
            $rc = $LASTEXITCODE
            $got = ((@($raw) | ForEach-Object { "$_" } | Where-Object { $_ -notmatch '^WARN: FFI' } | ForEach-Object { $_.TrimEnd() }) -join "`n").TrimEnd()
            if ($rc -eq 0 -and $got -eq $expected) { $pass++; "PASS $m/$name" }
            else { $fail++; "FAIL $m/$name (rc=$rc)"; "  beklenen: " + ($expected -replace "`n", ' | '); "  gelen   : " + ($got -replace "`n", ' | ') }
        }
    }
}
finally {
    Pop-Location
    Remove-Item -Recurse -Force $work -ErrorAction SilentlyContinue
}
"Toplam: {0}   PASS: {1}   FAIL: {2}" -f ($pass + $fail), $pass, $fail
if ($fail -gt 0) { exit 1 }
