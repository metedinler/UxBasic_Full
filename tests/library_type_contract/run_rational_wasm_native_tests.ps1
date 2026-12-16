param([Alias('Uxb')][string]$Compiler = 'bin/uxb.exe')
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$compiler = (Resolve-Path (Join-Path $root $Compiler)).Path
$wabt = Join-Path $root 'tools/wabt/bin/wat2wasm.exe'
$node = (Get-Command node -ErrorAction Stop).Source
$source = Join-Path $PSScriptRoot 'rational_mir_ops_value.uxb'
$work = Join-Path $root 'tmp/rational_wasm_native'
[void](New-Item -ItemType Directory -Force $work)
$wat = Join-Path $work 'program.wat'; $wasm = Join-Path $work 'program.wasm'
$gen = @(& $compiler wat $source --emit-wasm --wat-out $wat --wasm-out $wasm "--wat2wasm=$wabt" --out-root $work 2>&1)
$genCode = $LASTEXITCODE
$wasmOut = @(& $node (Join-Path $work 'run_wasm.js') 2>&1)
$wasmCode = $LASTEXITCODE
$wasmText = (($wasmOut | Where-Object { $_.Trim() -ne '' -and $_ -notmatch '^INFO:' }) -join "`n").Trim()
$wasmOk = $genCode -eq 0 -and $wasmCode -eq 0 -and $wasmText -ceq "2/1`n24/1`n3/2"
$diag = Join-Path $work 'native_diagnostics.json'
$nativeOut = @(& $compiler bld $source --build-x64 --all-diagnostics-json-out $diag 2>&1)
$nativeCode = $LASTEXITCODE
$nativeText = ($nativeOut -join "`n")
$nativeRun = @()
if ($nativeCode -eq 0) { $nativeRun = @(& (Join-Path $root 'build/son/exe/x64_build/program.exe') 2>&1) }
$nativeRunCode = $LASTEXITCODE
$nativeActual = (($nativeRun | Where-Object { $_.Trim() -ne '' -and $_ -notmatch '^INFO:' }) -join "`n").Trim()
$nativeOk = $nativeCode -eq 0 -and $nativeRunCode -eq 0 -and $nativeActual -ceq "2/1`n24/1`n3/2"
Write-Host ("PASS wasm_rational_execution=" + $wasmOk)
Write-Host ("PASS native_rational_execution=" + $nativeOk)
Write-Host "Toplam: 2 PASS: $([int]$wasmOk + [int]$nativeOk) FAIL: $([int](!$wasmOk) + [int](!$nativeOk))"
if (-not ($wasmOk -and $nativeOk)) { exit 1 }
