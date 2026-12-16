param([string]$Compiler = "bin\uxb.exe")
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$repo = Split-Path (Split-Path $root -Parent) -Parent
if (-not [IO.Path]::IsPathRooted($Compiler)) { $Compiler = Join-Path $repo $Compiler }
$src = Join-Path $root "len_array.uxb"
$checks = [ordered]@{
  AST = ((& $Compiler run $src 2>&1) -join "`n") -replace "`r", ""
  MIR = ((& $Compiler run $src --interpreter-backend MIR 2>&1) -join "`n") -replace "`r", ""
}
$bt = ((& $Compiler bld $src 2>&1) -join "`n") -replace "`r", ""
$m = [regex]::Match($bt, "build tamamlandi: (.+)")
if ($m.Success) { $checks.x64 = ((& $m.Groups[1].Value.Trim() 2>&1) -join "`n") -replace "`r", "" } else { $checks.x64 = "BUILDFAIL" }
$pass = 0
foreach ($name in $checks.Keys) {
  $actual = (($checks[$name] -split "`n") | Where-Object { $_ -notmatch '^INFO|^WARN|^\s*$' }) -join "`n"
  if ($actual.Trim() -eq "3") { $pass++; Write-Host "PASS $name/len_array" } else { Write-Host "FAIL $name/len_array actual=$actual" }
}
if ($pass -ne $checks.Count) { exit 1 }
$neg = Join-Path $root "len_scalar_negative.uxb"
$astNeg = ((& $Compiler run $neg 2>&1) -join "`n") -replace "`r", ""
$mirNeg = ((& $Compiler run $neg --interpreter-backend MIR 2>&1) -join "`n") -replace "`r", ""
if ($astNeg -match 'LEN expects a text operand|LEN invalid|LEN selector must') { Write-Host "PASS AST/len_scalar_negative" } else { Write-Host "FAIL AST/len_scalar_negative"; exit 1 }
if ($mirNeg -match 'LEN expects a text operand|LEN invalid|LEN selector must') { Write-Host "PASS MIR/len_scalar_negative" } else { Write-Host "FAIL MIR/len_scalar_negative"; exit 1 }
$param = Join-Path $root "len_array_param.uxb"
$paramAst = ((& $Compiler run $param 2>&1) -join "`n") -replace "`r", ""
$paramMir = ((& $Compiler run $param --interpreter-backend MIR 2>&1) -join "`n") -replace "`r", ""
if ($paramAst -match '(?m)^5$') { Write-Host "PASS AST/len_array_param" } else { Write-Host "FAIL AST/len_array_param"; exit 1 }
if ($paramMir -match '(?m)^5$') { Write-Host "PASS MIR/len_array_param" } else { Write-Host "FAIL MIR/len_array_param"; exit 1 }
foreach ($webCase in @(@("len_array.uxb", "3"), @("len_array_redim.uxb", "5"), @("len_array_multidim.uxb", "6"))) {
  $jsOut = Join-Path $env:TEMP ("uxb_len_" + [IO.Path]::GetFileNameWithoutExtension($webCase[0]) + ".js")
  $jsBuild = ((& $Compiler jsw (Join-Path $root $webCase[0]) --emit-js --js-out $jsOut 2>&1) -join "`n")
  if (-not (Test-Path $jsOut)) { Write-Host "FAIL JS/$($webCase[0]) artifact"; exit 1 }
  $jsText = ((& node $jsOut 2>&1) -join "`n") -replace "`r", ""
  $jsActual = (($jsText -split "`n") | Where-Object { $_ -notmatch '^INFO|^WARN|^\s*$' }) -join "`n"
  if ($jsActual.Trim() -eq $webCase[1]) { Write-Host "PASS JS/$($webCase[0])" } else { Write-Host "FAIL JS/$($webCase[0]) actual=$jsActual"; exit 1 }
}
if (Test-Path (Join-Path $repo 'tools\wabt\bin\wat2wasm.exe')) {
  $wabt = Join-Path $repo 'tools\wabt\bin\wat2wasm.exe'
  foreach ($webCase in @(@("len_array.uxb", "3"), @("len_array_redim.uxb", "5"), @("len_array_multidim.uxb", "6"))) {
    $wasmDir = Join-Path $env:TEMP ("uxb_len_wasm_" + [guid]::NewGuid().ToString('N'))
    New-Item -ItemType Directory -Path $wasmDir | Out-Null
    try {
      & $Compiler wat (Join-Path $root $webCase[0]) --emit-wasm --wat-out (Join-Path $wasmDir 'program.wat') --wasm-out (Join-Path $wasmDir 'program.wasm') --wat2wasm $wabt --out-root $wasmDir 2>&1 | Out-Null
      $watCode = $LASTEXITCODE
      $wasmRunner = Join-Path $wasmDir 'run_wasm.js'
      if ($watCode -eq 0 -and (Test-Path $wasmRunner)) {
        $wasmText = ((& node $wasmRunner 2>&1) -join "`n") -replace "`r", ""
        $wasmActual = (($wasmText -split "`n") | Where-Object { $_ -notmatch '^INFO|^WARN|^\s*$' }) -join "`n"
        if ($wasmActual.Trim() -eq $webCase[1]) { Write-Host "PASS WASM/$($webCase[0])" } else { Write-Host "FAIL WASM/$($webCase[0]) actual=$wasmActual"; exit 1 }
      } else { Write-Host "FAIL WASM/$($webCase[0]) build=$watCode"; exit 1 }
    } finally { Remove-Item -LiteralPath $wasmDir -Recurse -Force -ErrorAction SilentlyContinue }
  }
} else { Write-Host "KNOWN-GAP WASM/r2_len_array: wat2wasm is not installed in this environment" }
Write-Host "SUMMARY $pass/$($checks.Count) static positive; parameter AST/MIR PASS; negative AST/MIR PASS"
exit 0
