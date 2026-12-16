param([string]$Compiler = "bin\uxb.exe")
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$repo = Split-Path (Split-Path $root -Parent) -Parent
if (-not [IO.Path]::IsPathRooted($Compiler)) { $Compiler = Join-Path $repo $Compiler }
$src = Join-Path $root "asc_mid_variable.uxb"
$expected = "49"
$checks = [ordered]@{}
$checks.AST = ((& $Compiler run $src 2>&1) -join "`n") -replace "`r", ""
$checks.MIR = ((& $Compiler run $src --interpreter-backend MIR 2>&1) -join "`n") -replace "`r", ""
$buildText = ((& $Compiler bld $src 2>&1) -join "`n")
$m = [regex]::Match($buildText, "build tamamlandi: (.+)")
if ($m.Success) { $checks.x64 = ((& $m.Groups[1].Value.Trim() 2>&1) -join "`n") -replace "`r", "" } else { $checks.x64 = "BUILDFAIL" }
$pass = 0
foreach ($name in $checks.Keys) {
    $lines = $checks[$name] -split "`n" | Where-Object { $_ -notmatch '^INFO|^\s*$' }
    $actual = ($lines -join "`n").Trim()
    if ($actual -eq $expected) { $pass++; Write-Host "PASS $name/asc_mid_variable" } else { Write-Host "FAIL $name/asc_mid_variable expected=$expected actual=$actual" }
}
Write-Host "SUMMARY $pass/$($checks.Count)"
if ($pass -ne $checks.Count) { exit 1 }
$negative = Join-Path $root "asc_mid_empty_negative.uxb"
$negativeText = ((& $Compiler run $negative 2>&1) -join "`n") -replace "`r", ""
if ($negativeText.Contains("ASC empty string")) { Write-Host "PASS AST/asc_mid_empty_negative" } else { Write-Host "FAIL AST/asc_mid_empty_negative"; exit 1 }
$negativeMirText = ((& $Compiler run $negative --interpreter-backend MIR 2>&1) -join "`n") -replace "`r", ""
if ($negativeMirText.Contains("ASC empty string")) { Write-Host "PASS MIR/asc_mid_empty_negative" } else { Write-Host "FAIL MIR/asc_mid_empty_negative"; exit 1 }
# S-773: --run-id verilmeyen derleme kalici build/son yuvasina yazar; "en yeni klasor" yerine sabit kimlik.
$nativeNegRunId = 'r2_string_edge_native_negative'
$nativeNegExe = Join-Path $repo ("build\{0}\exe\x64_build\program.exe" -f $nativeNegRunId)
if (Test-Path $nativeNegExe) { Remove-Item $nativeNegExe -Force }
$nativeNegBuild = ((& $Compiler bld $negative --quiet --run-id $nativeNegRunId 2>&1) -join "`n")
if (Test-Path $nativeNegExe) {
    $nativeNegOut = [IO.Path]::GetTempFileName()
    $nativeNegErr = [IO.Path]::GetTempFileName()
    try {
        $nativeNegProc = Start-Process -FilePath $nativeNegExe -Wait -PassThru -NoNewWindow -RedirectStandardOutput $nativeNegOut -RedirectStandardError $nativeNegErr
        $nativeNegText = ((Get-Content $nativeNegOut -Raw -ErrorAction SilentlyContinue) + (Get-Content $nativeNegErr -Raw -ErrorAction SilentlyContinue))
        if ($nativeNegProc.ExitCode -ne 0 -and $nativeNegText -match 'ASC empty string') { Write-Host "PASS x64/asc_mid_empty_negative" } else { Write-Host "FAIL x64/asc_mid_empty_negative"; exit 1 }
    } finally { Remove-Item $nativeNegOut,$nativeNegErr -Force -ErrorAction SilentlyContinue }
} else { Write-Host "FAIL x64/asc_mid_empty_negative build"; exit 1 }
exit 0
