[CmdletBinding()]
param(
    [string]$Compiler = (Join-Path $PSScriptRoot '..\..\build\compiler\uxb_x64.new.exe')
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$wat2wasm = (Resolve-Path (Join-Path $root 'tools\wabt\bin\wat2wasm.exe')).Path
$node = (Get-Command node).Source
$positive = Join-Path $PSScriptRoot 'ref_inline_field_bounds.uxb'
$negative = Join-Path $PSScriptRoot 'ref_inline_field_bounds_negative.uxb'
$stamp = [Guid]::NewGuid().ToString('N').Substring(0, 8)
$out = Join-Path $PSScriptRoot ("out\inline_field_backend_" + $stamp)
$pass = 0
$fail = 0

function Check([string]$Name, [bool]$Ok, [string]$Detail = '') {
    if ($Ok) { $script:pass++; Write-Host "PASS $Name" }
    else { $script:fail++; Write-Host "FAIL $Name $Detail" }
}

try {
    $jsOut = Join-Path $out 'js'
    $jsLog = (& $Compiler run $positive --target js --out-root $jsOut 2>&1) -join "`n"
    Check 'JS inline TYPE-field positive' ($LASTEXITCODE -eq 0 -and $jsLog -match '(?m)^two\s*$' -and $jsLog -match '(?m)^three\s*$') $jsLog

    $nativeOut = Join-Path $out 'native'
    $nativeLog = (& $Compiler bld $positive --build-x64 --out-root $nativeOut 2>&1) -join "`n"
    $nativeExe = Get-ChildItem $nativeOut -Filter program.exe -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1 -ExpandProperty FullName
    $nativeRun = if ($nativeExe) { (& $nativeExe 2>&1) -join "`n" } else { '' }
    Check 'native x64 inline TYPE-field positive' ($nativeExe -and $nativeRun -match '(?m)^two\s*$' -and $nativeRun -match '(?m)^three\s*$') $nativeLog

    $wasmOut = Join-Path $out 'wasm'
    $wat = Join-Path $wasmOut 'program.wat'
    $wasm = Join-Path $wasmOut 'program.wasm'
    $wasmLog = (& $Compiler wat $positive --emit-wasm --wat-out $wat --wasm-out $wasm --wat2wasm $wat2wasm --out-root $wasmOut 2>&1) -join "`n"
    $wasmRun = if (Test-Path (Join-Path $wasmOut 'run_wasm.js')) { (& $node (Join-Path $wasmOut 'run_wasm.js') 2>&1) -join "`n" } else { '' }
    Check 'WASM inline TYPE-field positive' ((Test-Path $wasm) -and $wasmRun -match '(?m)^two\s*$' -and $wasmRun -match '(?m)^three\s*$') $wasmLog

    $negOut = Join-Path $out 'wasm_negative'
    $negWat = Join-Path $negOut 'program.wat'
    $negWasm = Join-Path $negOut 'program.wasm'
    & $Compiler wat $negative --emit-wasm --wat-out $negWat --wasm-out $negWasm --wat2wasm $wat2wasm --out-root $negOut *> $null
    $oldErrorAction = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    $negRun = if (Test-Path (Join-Path $negOut 'run_wasm.js')) { (& $node (Join-Path $negOut 'run_wasm.js') 2>&1) -join "`n" } else { '' }
    $negExit = $LASTEXITCODE
    $ErrorActionPreference = $oldErrorAction
    Check 'WASM inline TYPE-field negative bounds' ($negExit -ne 0 -and $negRun -match 'array index out of bounds') $negRun
}
finally {
    if (Test-Path $out) { Remove-Item $out -Recurse -Force -ErrorAction SilentlyContinue }
}

Write-Output "TOTAL PASS=$pass FAIL=$fail"
if ($fail -ne 0) { exit 1 }
